from marshmallow import Schema, fields, validate

from app.schemas.common import PaginatedResponseSchema


class CategoryNestedSchema(Schema):
    id = fields.Int()
    name = fields.Str()


class SupplierNestedSchema(Schema):
    id = fields.Int()
    name = fields.Str()


class ProductSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    description = fields.Str(allow_none=True)
    price = fields.Decimal(required=True, as_string=True, validate=validate.Range(min=0))
    stock = fields.Int(required=True, validate=validate.Range(min=0))
    category_id = fields.Int(required=True)
    supplier_id = fields.Int(required=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        ordered = True
        example = {
            "id": 1,
            "name": "Chai",
            "description": "10 boxes x 20 bags",
            "price": "18.00",
            "stock": 39,
            "category_id": 1,
            "supplier_id": 1,
            "created_at": "2024-01-01T12:00:00Z",
            "updated_at": "2024-01-10T12:00:00Z",
        }


class ProductListSchema(Schema):
    id = fields.Int()
    name = fields.Str()
    description = fields.Str()
    price = fields.Decimal(as_string=True)
    stock = fields.Int()
    category_id = fields.Int()
    supplier_id = fields.Int()

    class Meta:
        ordered = True
        example = {
            "id": 1,
            "name": "Chai",
            "description": "10 boxes x 20 bags",
            "price": "18.00",
            "stock": 39,
            "category_id": 1,
            "supplier_id": 1,
        }


class ProductDetailSchema(ProductSchema):
    category = fields.Nested(CategoryNestedSchema, dump_only=True)
    supplier = fields.Nested(SupplierNestedSchema, dump_only=True)

    class Meta(ProductSchema.Meta):
        example = {
            "id": 1,
            "name": "Chai",
            "description": "10 boxes x 20 bags",
            "price": "18.00",
            "stock": 39,
            "category_id": 1,
            "supplier_id": 1,
            "category": {"id": 1, "name": "Beverages"},
            "supplier": {"id": 1, "name": "Exotic Liquids"},
            "created_at": "2024-01-01T12:00:00Z",
            "updated_at": "2024-01-10T12:00:00Z",
        }


class ProductListResponseSchema(PaginatedResponseSchema):
    data = fields.List(fields.Nested(ProductListSchema))

    class Meta:
        ordered = True
        example = {
            "page": 1,
            "per_page": 20,
            "total": 77,
            "pages": 4,
            "data": [
                {
                    "id": 1,
                    "name": "Chai",
                    "description": "10 boxes x 20 bags",
                    "price": "18.00",
                    "stock": 39,
                    "category_id": 1,
                    "supplier_id": 1,
                }
            ],
        }
