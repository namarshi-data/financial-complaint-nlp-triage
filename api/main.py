from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel, Field

from complaint_ai.agents.priority import score_priority
from complaint_ai.agents.response_agent import generate_response
from complaint_ai.models.predict import predict_category
from complaint_ai.rag.retriever import PolicyRetriever

logger = logging.getLogger(__name__)

RAG_INDEX_PATH = Path("models/policy_faiss.index")
RAG_METADATA_PATH = Path("models/policy_metadata.json")


app = FastAPI(
    title="Financial Complaint Intelligence API",
    version="0.1.0",
    description=(
        "API for financial complaint classification, priority scoring, "
        "RAG-based policy retrieval, and analyst-reviewable response drafting."
    ),
)


class ComplaintRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=20,
        description="Customer complaint text to classify and analyze.",
    )
    generate_reply: bool = Field(
        default=True,
        description="Whether to generate an analyst-reviewable draft response.",
    )


class HealthResponse(BaseModel):
    status: str
    rag_index_available: bool


def _to_dict(obj: Any) -> dict[str, Any]:
    """
    Convert Pydantic models, dataclasses, or simple Python objects to dictionaries.
    """

    if hasattr(obj, "model_dump"):
        return obj.model_dump()

    if hasattr(obj, "dict"):
        return obj.dict()

    if hasattr(obj, "__dict__"):
        return dict(obj.__dict__)

    return {"value": str(obj)}


def _clean_text_preview(text: str | None) -> str | None:
    """
    Convert multiline text into a single-line preview for cleaner Swagger/API display.
    The full formatted response is still returned separately.
    """

    if not text:
        return None

    return " ".join(text.split())


def _rag_available() -> bool:
    return RAG_INDEX_PATH.exists() and RAG_METADATA_PATH.exists()


def _retrieve_policies(complaint_text: str, k: int = 3) -> list[dict[str, Any]]:
    """
    Retrieve relevant complaint-handling policy guidance.
    If the RAG index is unavailable or retrieval fails, return an empty list.
    """

    if not _rag_available():
        return []

    try:
        retriever = PolicyRetriever(
            index_path=RAG_INDEX_PATH,
            metadata_path=RAG_METADATA_PATH,
        )
        return retriever.search(complaint_text, k=k)

    except Exception as exc:  # noqa: BLE001
        logger.warning("Policy retrieval failed: %s", exc)
        return []


@app.get("/health", response_model=HealthResponse, tags=["System"])
def health() -> HealthResponse:
    return HealthResponse(
        status="ok",
        rag_index_available=_rag_available(),
    )


@app.post("/predict", tags=["Prediction"])
def predict(request: ComplaintRequest) -> dict[str, Any]:
    """
    Classify a financial customer complaint, score priority, retrieve relevant
    policy guidance, and optionally generate an analyst-reviewable draft response.
    """

    prediction = predict_category(request.text)

    priority_result = score_priority(
        request.text,
        category=prediction["label"],
        confidence=prediction.get("confidence"),
    )

    retrieved_policies = _retrieve_policies(request.text, k=3)

    draft_response: str | None = None

    if request.generate_reply:
        draft_response = generate_response(
            category=prediction["label"],
            priority=priority_result.priority,
            complaint_text=request.text,
            retrieved_policies=[policy["text"] for policy in retrieved_policies],
        )

    return {
        "prediction": prediction,
        "priority": _to_dict(priority_result),
        "rag": {
            "enabled": _rag_available(),
            "retrieved_policy_count": len(retrieved_policies),
            "retrieved_policies": retrieved_policies,
        },
        "draft_response_preview": _clean_text_preview(draft_response),
        "draft_response": draft_response,
    }