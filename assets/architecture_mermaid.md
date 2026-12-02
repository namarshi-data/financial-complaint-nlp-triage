```mermaid
flowchart TD
    raw[CFPB complaints CSV] --> validate[Schema and data-quality checks]
    validate --> prep[Text cleaning and label mapping]
    prep --> tfidf[TF-IDF models: logistic regression, linear SVC, naive Bayes]
    prep --> lstm[LSTM + attention]
    prep --> bert[DistilBERT on balanced samples]
    tfidf --> compare[Model comparison]
    lstm --> compare
    bert --> compare
    compare --> serve[Streamlit app / FastAPI]
    serve --> risk[Priority rules and review flag]
    policies[Five demo policy documents] --> index[TF-IDF index, or embeddings + FAISS]
    index --> rag[Policy retriever]
    risk --> agent[Reply draft: template, or Azure OpenAI if configured]
    rag --> agent
    agent --> review[Analyst review]
    prep --> bi[Notebook 07: Power BI exports]
```
