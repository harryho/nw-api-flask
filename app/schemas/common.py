from marshmallow import Schema, fields, validate


class PaginationSchema(Schema):
    page = fields.Int(load_default=1, validate=validate.Range(min=1))
    per_page = fields.Int(load_default=20, validate=validate.Range(min=1, max=100))
    sort_by = fields.Str(allow_none=True)
    order = fields.Str(allow_none=True, validate=validate.OneOf(["asc", "desc"]))


class PaginatedResponseSchema(Schema):
    page = fields.Int()
    per_page = fields.Int()
    total = fields.Int()
    pages = fields.Int()
    data = fields.List(fields.Dict())
