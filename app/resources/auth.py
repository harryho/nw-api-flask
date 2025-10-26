from flask import current_app
from flask.views import MethodView
from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
    get_jwt,
    get_jwt_identity,
    jwt_required,
)
from flask_smorest import Blueprint, abort

from app import db_session
from app.models import User
from app.schemas.auth_schema import LoginSchema, MessageSchema, TokenResponseSchema

blp = Blueprint("auth", "auth", url_prefix="/api/v1/auth", description="Authentication")


@blp.route("/login")
class Login(MethodView):
    @blp.arguments(LoginSchema)
    @blp.response(200, TokenResponseSchema)
    def post(self, login_data):
        email = login_data["email"]
        password = login_data["password"]

        user = db_session.query(User).filter_by(email=email).first()

        if not user or not user.check_password(password):
            current_app.logger.warning(f"Failed login attempt for: {email}")
            abort(401, message="Invalid email or password")

        if not user.is_active:
            current_app.logger.warning(f"Login attempt for inactive user: {email}")
            abort(403, message="Account is inactive")

        additional_claims = {"role": user.role.value, "email": user.email}

        access_token = create_access_token(identity=user.id, additional_claims=additional_claims)
        refresh_token = create_refresh_token(identity=user.id, additional_claims=additional_claims)

        current_app.logger.info(f"User logged in: {email}")

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "Bearer",
        }


@blp.route("/refresh")
class Refresh(MethodView):
    @jwt_required(refresh=True)
    @blp.response(200, TokenResponseSchema)
    def post(self):
        identity = get_jwt_identity()
        claims = get_jwt()

        additional_claims = {"role": claims.get("role"), "email": claims.get("email")}

        access_token = create_access_token(identity=identity, additional_claims=additional_claims)

        return {"access_token": access_token, "token_type": "Bearer"}


@blp.route("/logout")
class Logout(MethodView):
    @jwt_required()
    @blp.response(200, MessageSchema)
    def post(self):
        return {"message": "Successfully logged out"}
