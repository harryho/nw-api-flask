import json
import os

from app.utils import secret_manager


def test_apply_secret_manager_env_skips_without_identifiers(monkeypatch):
    monkeypatch.delenv("SECRET_MANAGER_PROJECT_ID", raising=False)
    monkeypatch.delenv("SECRET_MANAGER_SECRET_NAME", raising=False)

    # Ensure cache is clear to avoid cross-test state
    secret_manager._load_secret_payload.cache_clear()

    # Should not raise or mutate environment when identifiers are absent
    before = dict(os.environ)
    secret_manager.apply_secret_manager_env()
    after = dict(os.environ)
    assert before == after


def test_apply_secret_manager_env_merges_payload(monkeypatch):
    secret_manager._load_secret_payload.cache_clear()

    monkeypatch.setenv("SECRET_MANAGER_PROJECT_ID", "demo-project")
    monkeypatch.setenv("SECRET_MANAGER_SECRET_NAME", "demo-secret")
    monkeypatch.setenv("SECRET_MANAGER_VERSION", "42")
    monkeypatch.setenv("JWT_SECRET_KEY", "pre-existing-secret")

    def fake_loader(path: str) -> str:
        expected = "projects/demo-project/secrets/demo-secret/versions/42"
        assert path == expected
        return json.dumps(
            {
                "DATABASE_URL": "postgresql://example",
                "JWT_SECRET_KEY": "secret-manager-value",
                "EXTRA_CONFIG": "enabled",
            }
        )

    monkeypatch.setattr(secret_manager, "_load_secret_payload", fake_loader)

    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.delenv("EXTRA_CONFIG", raising=False)

    secret_manager.apply_secret_manager_env()

    assert os.environ["DATABASE_URL"] == "postgresql://example"
    # Existing env variables should not be overridden
    assert os.environ["JWT_SECRET_KEY"] == "pre-existing-secret"
    assert os.environ["EXTRA_CONFIG"] == "enabled"

    # Cleanup new keys to avoid leaking into other tests
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.delenv("EXTRA_CONFIG", raising=False)
