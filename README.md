
# Virtual environment banayein
uv venv

# Activate karein
.venv\Scripts\activate

uv --version
uv run python --version

fastapi dev
# ya
uv run uvicorn main:app --reload