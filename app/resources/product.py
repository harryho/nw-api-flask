from flask import request
from flask.views import MethodView
from flask_jwt_extended import jwt_required
from flask_smorest import Blueprint, abort

from app import db_session
from app.models import Category, Product, Supplier
from app.schemas.product_schema import (
    ProductDetailSchema,
    ProductListResponseSchema,
    ProductSchema,
)
from app.utils.decorators import admin_required, manager_or_admin_required

blp = Blueprint("products", "products", url_prefix="/api/v1/products", description="Product operations")


@blp.route("/")
class ProductList(MethodView):
    @jwt_required()
    @blp.response(200, ProductListResponseSchema)
    def get(self):
        query = db_session.query(Product)

        category_id = request.args.get("category_id", type=int)
        if category_id:
            query = query.filter(Product.category_id == category_id)

        supplier_id = request.args.get("supplier_id", type=int)
        if supplier_id:
            query = query.filter(Product.supplier_id == supplier_id)

        min_price = request.args.get("min_price", type=float)
        if min_price is not None:
            query = query.filter(Product.price >= min_price)

        max_price = request.args.get("max_price", type=float)
        if max_price is not None:
            query = query.filter(Product.price <= max_price)

        in_stock = request.args.get("in_stock", type=lambda v: v.lower() == "true")
        if in_stock is not None:
            if in_stock:
                query = query.filter(Product.stock > 0)
            else:
                query = query.filter(Product.stock == 0)

        sort_by = request.args.get("sort_by", "name")
        order = request.args.get("order", "asc")

        if hasattr(Product, sort_by):
            order_column = getattr(Product, sort_by)
            if order == "desc":
                order_column = order_column.desc()
            query = query.order_by(order_column)

        page = request.args.get("page", 1, type=int)
        per_page = request.args.get("per_page", 20, type=int)

        if per_page > 100:
            per_page = 100

        offset = (page - 1) * per_page
        total = query.count()
        products = query.limit(per_page).offset(offset).all()
        pages = (total + per_page - 1) // per_page if total else 0

        return {
            "page": page,
            "per_page": per_page,
            "total": total,
            "pages": pages,
            "data": products,
        }

    @jwt_required()
    @admin_required
    @blp.arguments(ProductSchema)
    @blp.response(201, ProductSchema)
    def post(self, product_data):
        category = db_session.query(Category).get(product_data["category_id"])
        if not category:
            abort(404, message="Category not found")

        supplier = db_session.query(Supplier).get(product_data["supplier_id"])
        if not supplier:
            abort(404, message="Supplier not found")

        product = Product(**product_data)
        db_session.add(product)
        db_session.commit()
        return product


@blp.route("/<int:product_id>")
class ProductDetail(MethodView):
    @jwt_required()
    @blp.response(200, ProductDetailSchema)
    def get(self, product_id):
        product = db_session.query(Product).get(product_id)
        if not product:
            abort(404, message="Product not found")

        return product

    @jwt_required()
    @manager_or_admin_required
    @blp.arguments(ProductSchema)
    @blp.response(200, ProductSchema)
    def put(self, product_data, product_id):
        product = db_session.query(Product).get(product_id)
        if not product:
            abort(404, message="Product not found")

        if "category_id" in product_data:
            category = db_session.query(Category).get(product_data["category_id"])
            if not category:
                abort(404, message="Category not found")

        if "supplier_id" in product_data:
            supplier = db_session.query(Supplier).get(product_data["supplier_id"])
            if not supplier:
                abort(404, message="Supplier not found")

        for key, value in product_data.items():
            setattr(product, key, value)

        db_session.commit()
        return product

    @jwt_required()
    @admin_required
    @blp.response(204)
    def delete(self, product_id):
        product = db_session.query(Product).get(product_id)
        if not product:
            abort(404, message="Product not found")

        db_session.delete(product)
        db_session.commit()
