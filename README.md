# Email Analyzer

This small script analyzes customer support emails using an Azure OpenAI resource endpoint and returns a single JSON analysis per email.

What it does
- Loads environment variables from a local `.env` file.
- Prompts you to paste a full, multiline customer email and type `END` on its own line.
- Sends the email to the Azure OpenAI `ChatCompletionsClient` and prints one JSON object extracted from the model response.

Prerequisites
- Python 3.8+ and a virtual environment. Install dependencies from `requirements.txt` in the `env` or your venv.
- An Azure OpenAI resource with a deployment name.

Required environment variables (copy `.env.example` → `.env` and fill values):

- `AZURE_INFERENCE_CREDENTIAL` — your API key
- `AZURE_OPENAI_ENDPOINT` — your resource endpoint (e.g. `https://<name>.openai.azure.com/`)
- `AZURE_OPENAI_DEPLOYMENT` — the deployment name

Usage

1. Create or update `.env` from `.env.example` with your values.
2. Run the script:

```powershell
python emailAnalyzer.py
```

3. Paste the customer email, then type `END` on a new line and press Enter. To exit anytime, type `quit`.

Notes
- The repository now ignores `.env` via `.gitignore` to avoid accidentally committing secrets.
- If you'd like the script to use a different sentinel (e.g. a single blank line) let me know and I can change it.
