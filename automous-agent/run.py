cd lmlm-runtime
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Example: local OpenAI-compatible inference server
export LMLM_MODEL_BASE_URL=http://127.0.0.1:1234/v1
export LMLM_MODEL=your-local-model-id
export LMLM_IPC_TOKEN="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"

uvicorn app:app --host 127.0.0.1 --port 8765
