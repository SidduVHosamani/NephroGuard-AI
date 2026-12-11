# Live AI research lab (local only)

The static GitHub Pages demo remains unchanged. This separate Python application sends only built-in fictional reports to a configured external model. No patient upload, diagnosis, clinical risk prediction, or treatment advice.

## Start on Windows

1. Download or clone the repository. Extract it if downloaded as ZIP.
2. Install Python 3.10+ if necessary (https://www.python.org/downloads/).
3. Open Command Prompt in the repository folder and run `py ai-local/app.py` (or `python ai-local/app.py`).
4. Enter your replacement NVIDIA API key when prompted. The default endpoint is https://integrate.api.nvidia.com/v1/chat/completions and the default model is meta/llama-3.1-8b-instruct. The key is hidden as you type and kept in process memory, not written to disk.
5. Open http://127.0.0.1:8765 in the browser. Choose a fictional case and AI task; click Run live AI analysis.
6. Stop with Ctrl+C. Each request may incur a charge under your provider plan.

## Compatibility and limitations

The NVIDIA NIM adapter defaults to the documented NVIDIA endpoint and model. It expects an OpenAI-compatible chat-completions request (Bearer authentication, messages, max_tokens, model) and a response at choices[0].message.content. If your provider uses a different schema, authentication, or token-limit field, the adapter needs to be changed. Do not guess an API URL; use official provider documentation. No actual provider connection has been verified yet.

The server binds to loopback only and checks Host, Origin and a random demo token. No secret is embedded in browser JavaScript. No public deployment is configured; do not expose this development server to the internet. Keep the original static demo ready for offline use. The AI output is unverified, not a diagnostic recommendation, and may invent information even with guardrails. Use only fictional data; the external provider receives the selected synthetic report.

Report extraction here means extracting values from built-in fictional text. PDF and image uploads/OCR and real patient data are intentionally not supported in this version. 

Optional environment variables: NEPHRO_API_URL, NEPHRO_MODEL, NEPHRO_API_KEY. Use a private shell or secret manager; never commit secrets to GitHub.
