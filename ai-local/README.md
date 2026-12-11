# NephroGuard AI — dual-provider research lab

1. Download and extract the repository ZIP. Install Python 3.10+ if needed.
2. Double-click Start_NephroGuard_AI.bat on Windows (or run python ai-local/app.py).
3. Select 1 for OpenAI GPT-6 Luna (default) or 2 for NVIDIA NIM Llama; choose 3 for offline mode (the default).
4. Enter a replacement API key privately at the hidden prompt. The browser opens automatically; if needed use the actual local URL printed in the terminal (ports 8765–8775). Keep the terminal open.
5. Choose a fictional case and task. Click Run live AI analysis. Ctrl+C stops the server.

OpenAI uses https://api.openai.com/v1/responses with model gpt-6-luna, store=false, and an output token limit. NVIDIA uses https://integrate.api.nvidia.com/v1/chat/completions. Provider access and grant quota must be verified with the issuer. No live inference test has been completed. The interface displays specific HTTP error codes for rejected credentials, model permissions and rate limits. There is no automatic failover or automatic spending: choose the provider at startup.

Optional private environment variables: OPENAI_API_KEY, NVIDIA_API_KEY, OPENAI_MODEL, NVIDIA_MODEL, NEPHRO_PROVIDER. A local .env in the extracted repository root is supported; only recognized settings are read and .env is gitignored. Never upload it. Hidden terminal entry avoids writing secrets to disk. Never commit credentials. Only the selected provider receives its own key, and redirects are disabled. Requests may incur charges.

Only built-in fictional reports are sent to the selected provider. No real patient records, medical diagnosis, treatment or validated clinical predictions. AI output is unverified. The server binds to loopback, not a public host. Original static GitHub Pages demo is unaffected. Embeddings and Smallest.ai voice are not integrated.
