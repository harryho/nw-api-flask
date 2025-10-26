from marshmallow import Schema, fields, validate

from app.schemas.common import PaginatedResponseSchema


class SupplierSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    contact_name = fields.Str(allow_none=True, validate=validate.Length(max=100))
    email = fields.Email(allow_none=True)
    phone = fields.Str(allow_none=True, validate=validate.Length(max=20))
    address = fields.Str(allow_none=True, validate=validate.Length(max=200))
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        ordered = True
        example = {
            "id": 1,
            "name": "Exotic Liquids",
            "contact_name": "Charlotte Cooper",
            "email": "charlotte@exoticliquids.com",
            "phone": "(171) 555-2222",
            "address": "49 Gilbert St., London EC1 4SD, UK",
            "created_at": "2024-01-01T12:00:00Z",
            "updated_at": "2024-01-10T12:00:00Z",
        }


class SupplierListSchema(Schema):
    id = fields.Int()
    name = fields.Str()
    contact_name = fields.Str()
    email = fields.Str()
    phone = fields.Str()

    class Meta:
        ordered = True
        example = {
            "id": 1,
            "name": "Exotic Liquids",
            "contact_name": "Charlotte Cooper",
            "email": "charlotte@exoticliquids.com",
            "phone": "(171) 555-2222",
        }


class SupplierListResponseSchema(PaginatedResponseSchema):
    data = fields.List(fields.Nested(SupplierListSchema))

    class Meta:
        ordered = True
        example = {
            "page": 1,
            "per_page": 20,
            "total": 29,
            "pages": 2,
            "data": [
                {
                    "id": 1,
                    "name": "Exotic Liquids",
                    "contact_name": "Charlotte Cooper",
                    "email": "charlotte@exoticliquids.com",
                    "phone": "(171) 555-2222",
                }
            ],
        }
