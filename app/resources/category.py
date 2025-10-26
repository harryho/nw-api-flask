from flask import request
from flask.views import MethodView
from flask_jwt_extended import jwt_required
from flask_smorest import Blueprint, abort

from app import db_session
from app.models import Category
from app.schemas.category_schema import CategoryListResponseSchema, CategorySchema
from app.utils.decorators import admin_required, manager_or_admin_required

blp = Blueprint("categories", "categories", url_prefix="/api/v1/categories", description="Category operations")


@blp.route("/")
class CategoryList(MethodView):
    @jwt_required()
    @blp.response(200, CategoryListResponseSchema)
    def get(self):
        query = db_session.query(Category)

        # Filtering by name (partial match)
        name_filter = request.args.get("name")
        if name_filter:
            query = query.filter(Category.name.ilike(f"%{name_filter}%"))

        # Sorting
        sort_by = request.args.get("sort_by", "name")
        order = request.args.get("order", "asc")

        if hasattr(Category, sort_by):
            order_column = getattr(Category, sort_by)
            if order == "desc":
                order_column = order_column.desc()
            query = query.order_by(order_column)

        # Pagination
        page = request.args.get("page", 1, type=int)
        per_page = request.args.get("per_page", 20, type=int)
        per_page = min(per_page, 100)  # Max 100 per page

        offset = (page - 1) * per_page
        total = query.count()
        categories = query.limit(per_page).offset(offset).all()
        pages = (total + per_page - 1) // per_page if total else 0

        return {
            "page": page,
            "per_page": per_page,
            "total": total,
            "pages": pages,
            "data": categories,
        }

    @jwt_required()
    @admin_required
    @blp.arguments(CategorySchema)
    @blp.response(201, CategorySchema)
    def post(self, category_data):
        existing = db_session.query(Category).filter_by(name=category_data["name"]).first()
        if existing:
            abort(409, message="Category with this name already exists")

        category = Category(**category_data)
        db_session.add(category)
        db_session.commit()
        return category


@blp.route("/<int:category_id>")
class CategoryDetail(MethodView):
    @jwt_required()
    @blp.response(200, CategorySchema)
    def get(self, category_id):
        category = db_session.query(Category).get(category_id)
        if not category:
            abort(404, message="Category not found")
        return category

    @jwt_required()
    @manager_or_admin_required
    @blp.arguments(CategorySchema)
    @blp.response(200, CategorySchema)
    def put(self, category_data, category_id):
        category = db_session.query(Category).get(category_id)
        if not category:
            abort(404, message="Category not found")

        for key, value in category_data.items():
            setattr(category, key, value)

        db_session.commit()
        return category

    @jwt_required()
    @admin_required
    @blp.response(204)
    def delete(self, category_id):
        category = db_session.query(Category).get(category_id)
        if not category:
            abort(404, message="Category not found")

        db_session.delete(category)
        db_session.commit()
