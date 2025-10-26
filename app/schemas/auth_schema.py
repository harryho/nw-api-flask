from marshmallow import Schema, fields, validate


class LoginSchema(Schema):
    email = fields.Email(required=True)
    password = fields.Str(required=True, validate=validate.Length(min=1))

    class Meta:
        ordered = True
        example = {"email": "admin@northwind.com", "password": "Admin123!"}


class TokenResponseSchema(Schema):
    access_token = fields.Str()
    refresh_token = fields.Str()
    token_type = fields.Str()

    class Meta:
        ordered = True
        example = {
            "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
            "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
            "token_type": "bearer",
        }


class MessageSchema(Schema):
    message = fields.Str()

    class Meta:
        ordered = True
        example = {"message": "Logged out successfully"}


class ErrorDetailSchema(Schema):
    field = fields.Str()
    message = fields.Str()

    class Meta:
        ordered = True
        example = {"field": "name", "message": "This field is required"}


class ErrorSchema(Schema):
    code = fields.Str()
    message = fields.Str()
    details = fields.List(fields.Nested(ErrorDetailSchema), allow_none=True)
    correlation_id = fields.Str(allow_none=True)

    class Meta:
        ordered = True
        example = {
            "code": "VALIDATION_ERROR",
            "message": "Invalid input data",
            "details": [{"field": "name", "message": "This field is required"}],
            "correlation_id": "123e4567-e89b-12d3-a456-426614174000",
        }


class ErrorResponseSchema(Schema):
    error = fields.Nested(ErrorSchema)

    class Meta:
        ordered = True
        example = {
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Invalid input data",
                "details": [
                    {"field": "name", "message": "This field is required"}
                ],
                "correlation_id": "123e4567-e89b-12d3-a456-426614174000",
            }
        }
