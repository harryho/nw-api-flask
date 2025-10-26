from functools import wraps

from flask import current_app
from flask_jwt_extended import get_jwt, verify_jwt_in_request

from app.models import UserRole


def role_required(roles):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            claims = get_jwt()
            user_role = claims.get("role")

            if user_role not in roles:
                current_app.logger.warning(f"Unauthorized access attempt with role: {user_role}")
                return {"error": {"code": "FORBIDDEN", "message": "Insufficient permissions"}}, 403

            return fn(*args, **kwargs)

        return wrapper

    return decorator


def admin_required(fn):
    return role_required([UserRole.ADMIN.value])(fn)


def manager_or_admin_required(fn):
    return role_required([UserRole.ADMIN.value, UserRole.MANAGER.value])(fn)
