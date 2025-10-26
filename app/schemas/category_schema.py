from marshmallow import Schema, fields, validate

from app.schemas.common import PaginatedResponseSchema


class CategorySchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=50))
    description = fields.Str(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        ordered = True
        example = {
            "id": 1,
            "name": "Beverages",
            "description": "Soft drinks, coffees, teas, beers, and ales",
            "created_at": "2024-01-01T12:00:00Z",
            "updated_at": "2024-01-10T12:00:00Z",
        }


class CategoryListSchema(Schema):
    id = fields.Int()
    name = fields.Str()
    description = fields.Str()

    class Meta:
        ordered = True
        example = {
            "id": 1,
            "name": "Beverages",
            "description": "Soft drinks, coffees, teas, beers, and ales",
        }


class CategoryListResponseSchema(PaginatedResponseSchema):
    data = fields.List(fields.Nested(CategoryListSchema))

    class Meta:
        ordered = True
        example = {
            "page": 1,
            "per_page": 20,
            "total": 3,
            "pages": 1,
            "data": [
                {
                    "id": 1,
                    "name": "Beverages",
                    "description": "Soft drinks, coffees, teas, beers, and ales",
                }
            ],
        }
