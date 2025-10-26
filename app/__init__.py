import logging
import sys

from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_smorest import Api
from pythonjsonlogger import jsonlogger
from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker

from app.config import config_by_name, settings

db_engine = None
db_session = None
jwt = JWTManager()
metrics = None


def create_app(config_name: str = None):
    app = Flask(__name__)

    if config_name is None:
        config_name = settings.FLASK_ENV

    app.config.from_object(config_by_name[config_name])

    setup_logging(app)
    setup_database(app)
    setup_jwt(app)
    setup_metrics(app)
    setup_api(app)

    CORS(app)

    return app


def setup_logging(app: Flask):
    log_handler = logging.StreamHandler(sys.stdout)
    formatter = jsonlogger.JsonFormatter(
        "%(asctime)s %(name)s %(levelname)s %(message)s %(correlation_id)s",
        rename_fields={
            "asctime": "timestamp",
            "levelname": "level",
            "name": "logger",
            "correlation_id": "correlationId",
        },
    )
    log_handler.setFormatter(formatter)

    app.logger.addHandler(log_handler)
    app.logger.setLevel(settings.LOG_LEVEL)

    # Setup correlation ID middleware
    from app.middleware.correlation import setup_correlation_middleware

    setup_correlation_middleware(app)


def setup_database(app: Flask):
    global db_engine, db_session

    db_engine = create_engine(
        app.config["SQLALCHEMY_DATABASE_URI"],
        **app.config["SQLALCHEMY_ENGINE_OPTIONS"],
    )
    session_factory = sessionmaker(bind=db_engine)
    db_session = scoped_session(session_factory)

    @app.teardown_appcontext
    def shutdown_session(exception=None):
        db_session.remove()


def setup_jwt(app: Flask):
    jwt.init_app(app)


def setup_metrics(app: Flask):
    global metrics
    from prometheus_flask_exporter import PrometheusMetrics

    metrics = PrometheusMetrics(app)
    metrics.info("app_info", "Northwind API", version="1.0.0")


def setup_api(app: Flask):
    api = Api(app)

    from app.resources.auth import blp as auth_blp
    from app.resources.category import blp as category_blp
    from app.resources.health import blp as health_blp
    from app.resources.product import blp as product_blp
    from app.resources.supplier import blp as supplier_blp

    api.register_blueprint(health_blp)
    api.register_blueprint(auth_blp)
    api.register_blueprint(category_blp)
    api.register_blueprint(product_blp)
    api.register_blueprint(supplier_blp)

    return api
