# Azure OpenAI Setup

The project runs without Azure OpenAI by using a local template response. Azure OpenAI can be enabled for response-drafting experiments when credentials and deployment access are available.

## Environment File

Create a `.env` file from `.env.example`.

```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-key
AZURE_OPENAI_DEPLOYMENT=your-deployment-name
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

## Security Notes

Do not commit the following to GitHub:

- `.env`
- API keys
- access tokens
- private endpoints
- cloud credentials
- customer data

Recommended `.gitignore` entries:

```text
.env
.env.*
*.key
credentials/
```

## Responsible-Use Notes

Generated responses are intended for analyst review only. They should not be sent directly to customers without human approval.

Before production use, an organization would need:

- PII redaction before LLM calls
- audit logging
- approved prompt templates
- human review controls
- compliance review
- monitoring for unsafe or incomplete responses
- approval from legal, privacy, risk, and business stakeholders
