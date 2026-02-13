"""Entrypoint for FastAPI app.

Load environment variables from a .env file before importing application
modules so services that read env vars at import time will see them.
"""
from dotenv import load_dotenv, find_dotenv

# Locate and load the nearest .env (project root) so service modules
# that call os.getenv(...) during import see the variables.
dotenv_path = find_dotenv()
if dotenv_path:
	load_dotenv(dotenv_path)
else:
	# Fallback to default behavior (loads .env in cwd if present)
	load_dotenv()


# The app is defined in `routes.api`; importing it here exposes `app`
# for uvicorn: `uvicorn backend.main:app --reload`