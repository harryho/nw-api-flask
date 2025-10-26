from flask import request
from flask.views import MethodView
from flask_jwt_extended import jwt_required
from flask_smorest import Blueprint, abort

from app import db_session
from app.models import Supplier
from app.schemas.supplier_schema import SupplierListResponseSchema, SupplierSchema
from app.utils.decorators import admin_required, manager_or_admin_required

blp = Blueprint("suppliers", "suppliers", url_prefix="/api/v1/suppliers", description="Supplier operations")


@blp.route("/")
class SupplierList(MethodView):
    @jwt_required()
    @blp.response(200, SupplierListResponseSchema)
    def get(self):
        query = db_session.query(Supplier)

        # Filtering by name (partial match)
        name_filter = request.args.get("name")
        if name_filter:
            query = query.filter(Supplier.name.ilike(f"%{name_filter}%"))

        # Filtering by country/city
        country_filter = request.args.get("country")
        if country_filter:
            query = query.filter(Supplier.address.ilike(f"%{country_filter}%"))

        # Sorting
        sort_by = request.args.get("sort_by", "name")
        order = request.args.get("order", "asc")

        if hasattr(Supplier, sort_by):
            order_column = getattr(Supplier, sort_by)
            if order == "desc":
                order_column = order_column.desc()
            query = query.order_by(order_column)

        # Pagination
        page = request.args.get("page", 1, type=int)
        per_page = request.args.get("per_page", 20, type=int)
        per_page = min(per_page, 100)  # Max 100 per page

        offset = (page - 1) * per_page
        total = query.count()
        suppliers = query.limit(per_page).offset(offset).all()
        pages = (total + per_page - 1) // per_page if total else 0

        return {
            "page": page,
            "per_page": per_page,
            "total": total,
            "pages": pages,
            "data": suppliers,
        }

    @jwt_required()
    @admin_required
    @blp.arguments(SupplierSchema)
    @blp.response(201, SupplierSchema)
    def post(self, supplier_data):
        if supplier_data.get("email"):
            existing = db_session.query(Supplier).filter_by(email=supplier_data["email"]).first()
            if existing:
                abort(409, message="Supplier with this email already exists")

        supplier = Supplier(**supplier_data)
        db_session.add(supplier)
        db_session.commit()
        return supplier


@blp.route("/<int:supplier_id>")
class SupplierDetail(MethodView):
    @jwt_required()
    @blp.response(200, SupplierSchema)
    def get(self, supplier_id):
        supplier = db_session.query(Supplier).get(supplier_id)
        if not supplier:
            abort(404, message="Supplier not found")
        return supplier

    @jwt_required()
    @manager_or_admin_required
    @blp.arguments(SupplierSchema)
    @blp.response(200, SupplierSchema)
    def put(self, supplier_data, supplier_id):
        supplier = db_session.query(Supplier).get(supplier_id)
        if not supplier:
            abort(404, message="Supplier not found")

        for key, value in supplier_data.items():
            setattr(supplier, key, value)

        db_session.commit()
        return supplier

    @jwt_required()
    @admin_required
    @blp.response(204)
    def delete(self, supplier_id):
        supplier = db_session.query(Supplier).get(supplier_id)
        if not supplier:
            abort(404, message="Supplier not found")

        db_session.delete(supplier)
        db_session.commit()
