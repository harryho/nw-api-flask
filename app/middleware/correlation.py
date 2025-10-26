import logging
import uuid

from flask import Flask, g, request


class CorrelationIdFilter(logging.Filter):
    def filter(self, record):
        record.correlation_id = getattr(g, "correlation_id", "N/A")
        return True


def setup_correlation_middleware(app: Flask):
    correlation_filter = CorrelationIdFilter()

    for handler in app.logger.handlers:
        handler.addFilter(correlation_filter)

    @app.before_request
    def inject_correlation_id():
        correlation_id = request.headers.get("X-Request-ID") or request.headers.get("X-Correlation-ID")
        if not correlation_id:
            correlation_id = str(uuid.uuid4())

        g.correlation_id = correlation_id

    @app.after_request
    def add_correlation_header(response):
        if hasattr(g, "correlation_id"):
            response.headers["X-Request-ID"] = g.correlation_id
            response.headers["X-Correlation-ID"] = g.correlation_id
        return response

    return app
