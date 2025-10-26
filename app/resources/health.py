from flask import current_app
from flask.views import MethodView
from flask_smorest import Blueprint

from app import db_engine

blp = Blueprint("health", "health", url_prefix="/healthz", description="Health check endpoints")


@blp.route("/live")
class LivenessProbe(MethodView):
    def get(self):
        return {"status": "ok"}, 200


@blp.route("/ready")
class ReadinessProbe(MethodView):
    def get(self):
        try:
            from sqlalchemy import text

            with db_engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            return {"status": "ready", "database": "connected"}, 200
        except Exception as e:
            current_app.logger.error(f"Readiness check failed: {str(e)}")
            return {"status": "not ready", "database": "disconnected"}, 503
