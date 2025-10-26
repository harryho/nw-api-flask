import json
import logging
import os
from functools import lru_cache

LOGGER = logging.getLogger(__name__)


@lru_cache(maxsize=1)
def _load_secret_payload(secret_path: str) -> str:
    """Fetch secret payload from GCP Secret Manager."""
    from google.cloud import secretmanager  # type: ignore

    client = secretmanager.SecretManagerServiceClient()
    response = client.access_secret_version(name=secret_path)
    return response.payload.data.decode("utf-8")


def apply_secret_manager_env() -> None:
    """Load configuration overrides from GCP Secret Manager into env vars."""
    secret_name = os.getenv("SECRET_MANAGER_SECRET_NAME")
    project_id = os.getenv("SECRET_MANAGER_PROJECT_ID")

    if not secret_name or not project_id:
        return

    version = os.getenv("SECRET_MANAGER_VERSION", "latest")
    secret_path = f"projects/{project_id}/secrets/{secret_name}/versions/{version}"

    try:
        payload = _load_secret_payload(secret_path)
    except ImportError:
        LOGGER.warning(
            "google-cloud-secret-manager dependency is not installed; skipping secret manager integration"
        )
        return
    except Exception as exc:  # pragma: no cover - defensive logging
        LOGGER.warning("Unable to read secrets from Secret Manager: %s", exc)
        return

    try:
        secrets = json.loads(payload)
    except json.JSONDecodeError as exc:
        LOGGER.warning("Secret Manager payload is not valid JSON: %s", exc)
        return

    for key, value in secrets.items():
        os.environ.setdefault(key, str(value))
