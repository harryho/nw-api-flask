import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.models import Category, Product, Supplier, User, UserRole


def create_seed_data(session):
    print("Creating seed data...")

    users = [
        {
            "email": "admin@northwind.com",
            "password": "Admin123!",
            "role": UserRole.ADMIN
        },
        {
            "email": "manager@northwind.com",
            "password": "Manager123!",
            "role": UserRole.MANAGER
        },
        {
            "email": "viewer@northwind.com",
            "password": "Viewer123!",
            "role": UserRole.VIEWER
        },
    ]

    for user_data in users:
        user = User(email=user_data["email"], role=user_data["role"])
        user.set_password(user_data["password"])
        session.add(user)

    categories = [
        {"name": "Beverages", "description": "Soft drinks, coffees, teas, beers, and ales"},
        {"name": "Condiments", "description": "Sweet and savory sauces, relishes, spreads, and seasonings"},
        {"name": "Confections", "description": "Desserts, candies, and sweet breads"},
        {"name": "Dairy Products", "description": "Cheeses"},
        {"name": "Grains/Cereals", "description": "Breads, crackers, pasta, and cereal"},
        {"name": "Meat/Poultry", "description": "Prepared meats"},
        {"name": "Produce", "description": "Dried fruit and bean curd"},
        {"name": "Seafood", "description": "Seaweed and fish"},
    ]

    for cat_data in categories:
        category = Category(**cat_data)
        session.add(category)

    session.flush()

    suppliers = [
        {
            "name": "Exotic Liquids",
            "contact_name": "Charlotte Cooper",
            "email": "charlotte@exoticliquids.com",
            "phone": "(171) 555-2222",
            "address": "49 Gilbert St., London EC1 4SD, UK",
        },
        {
            "name": "New Orleans Cajun Delights",
            "contact_name": "Shelley Burke",
            "email": "shelley@cajundelights.com",
            "phone": "(100) 555-4822",
            "address": "P.O. Box 78934, New Orleans, LA 70117, USA",
        },
        {
            "name": "Grandma Kelly's Homestead",
            "contact_name": "Regina Murphy",
            "email": "regina@grandmakellys.com",
            "phone": "(313) 555-5735",
            "address": "707 Oxford Rd., Ann Arbor, MI 48104, USA",
        },
        {
            "name": "Tokyo Traders",
            "contact_name": "Yoshi Nagase",
            "email": "yoshi@tokyotraders.com",
            "phone": "(03) 3555-5011",
            "address": "9-8 Sekimai Musashino-shi, Tokyo 100, Japan",
        },
        {
            "name": "Cooperativa de Quesos",
            "contact_name": "Antonio del Valle Saavedra",
            "email": "antonio@coopquesos.com",
            "phone": "(98) 598 76 54",
            "address": "Calle del Rosal 4, Oviedo 33007, Spain",
        },
    ]

    for sup_data in suppliers:
        supplier = Supplier(**sup_data)
        session.add(supplier)

    session.flush()

    cat_beverages = session.query(Category).filter_by(name="Beverages").first()
    cat_condiments = session.query(Category).filter_by(name="Condiments").first()
    cat_confections = session.query(Category).filter_by(name="Confections").first()
    cat_dairy = session.query(Category).filter_by(name="Dairy Products").first()
    cat_grains = session.query(Category).filter_by(name="Grains/Cereals").first()
    cat_meat = session.query(Category).filter_by(name="Meat/Poultry").first()
    cat_produce = session.query(Category).filter_by(name="Produce").first()
    cat_seafood = session.query(Category).filter_by(name="Seafood").first()

    sup_exotic = session.query(Supplier).filter_by(name="Exotic Liquids").first()
    sup_cajun = session.query(Supplier).filter_by(name="New Orleans Cajun Delights").first()
    sup_grandma = session.query(Supplier).filter_by(name="Grandma Kelly's Homestead").first()
    sup_tokyo = session.query(Supplier).filter_by(name="Tokyo Traders").first()
    sup_coop = session.query(Supplier).filter_by(name="Cooperativa de Quesos").first()

    products = [
        {"name": "Chai", "description": "10 boxes x 20 bags", "price": 18.00, "stock": 39, "category_id": cat_beverages.id, "supplier_id": sup_exotic.id},
        {"name": "Chang", "description": "24 - 12 oz bottles", "price": 19.00, "stock": 17, "category_id": cat_beverages.id, "supplier_id": sup_exotic.id},
        {"name": "Aniseed Syrup", "description": "12 - 550 ml bottles", "price": 10.00, "stock": 13, "category_id": cat_condiments.id, "supplier_id": sup_exotic.id},
        {"name": "Chef Anton's Cajun Seasoning", "description": "48 - 6 oz jars", "price": 22.00, "stock": 53, "category_id": cat_condiments.id, "supplier_id": sup_cajun.id},
        {"name": "Chef Anton's Gumbo Mix", "description": "36 boxes", "price": 21.35, "stock": 0, "category_id": cat_condiments.id, "supplier_id": sup_cajun.id},
        {"name": "Grandma's Boysenberry Spread", "description": "12 - 8 oz jars", "price": 25.00, "stock": 120, "category_id": cat_condiments.id, "supplier_id": sup_grandma.id},
        {"name": "Uncle Bob's Organic Dried Pears", "description": "12 - 1 lb pkgs.", "price": 30.00, "stock": 15, "category_id": cat_produce.id, "supplier_id": sup_grandma.id},
        {"name": "Northwoods Cranberry Sauce", "description": "12 - 12 oz jars", "price": 40.00, "stock": 6, "category_id": cat_condiments.id, "supplier_id": sup_grandma.id},
        {"name": "Mishi Kobe Niku", "description": "18 - 500 g pkgs.", "price": 97.00, "stock": 29, "category_id": cat_meat.id, "supplier_id": sup_tokyo.id},
        {"name": "Ikura", "description": "12 - 200 ml jars", "price": 31.00, "stock": 31, "category_id": cat_seafood.id, "supplier_id": sup_tokyo.id},
        {"name": "Queso Cabrales", "description": "1 kg pkg.", "price": 21.00, "stock": 22, "category_id": cat_dairy.id, "supplier_id": sup_coop.id},
        {"name": "Queso Manchego La Pastora", "description": "10 - 500 g pkgs.", "price": 38.00, "stock": 86, "category_id": cat_dairy.id, "supplier_id": sup_coop.id},
        {"name": "Konbu", "description": "2 kg box", "price": 6.00, "stock": 24, "category_id": cat_seafood.id, "supplier_id": sup_tokyo.id},
        {"name": "Tofu", "description": "40 - 100 g pkgs.", "price": 23.25, "stock": 35, "category_id": cat_produce.id, "supplier_id": sup_tokyo.id},
        {"name": "Genen Shouyu", "description": "24 - 250 ml bottles", "price": 15.50, "stock": 39, "category_id": cat_condiments.id, "supplier_id": sup_tokyo.id},
        {"name": "Pavlova", "description": "32 - 500 g boxes", "price": 17.45, "stock": 29, "category_id": cat_confections.id, "supplier_id": sup_exotic.id},
        {"name": "Alice Mutton", "description": "20 - 1 kg tins", "price": 39.00, "stock": 0, "category_id": cat_meat.id, "supplier_id": sup_cajun.id},
        {"name": "Carnarvon Tigers", "description": "16 kg pkg.", "price": 62.50, "stock": 42, "category_id": cat_seafood.id, "supplier_id": sup_cajun.id},
        {"name": "Teatime Chocolate Biscuits", "description": "10 boxes x 12 pieces", "price": 9.20, "stock": 25, "category_id": cat_confections.id, "supplier_id": sup_exotic.id},
        {"name": "Sir Rodney's Marmalade", "description": "30 gift boxes", "price": 81.00, "stock": 40, "category_id": cat_confections.id, "supplier_id": sup_exotic.id},
        {"name": "Sir Rodney's Scones", "description": "24 pkgs. x 4 pieces", "price": 10.00, "stock": 3, "category_id": cat_confections.id, "supplier_id": sup_exotic.id},
        {"name": "Gustaf's Knäckebröd", "description": "24 - 500 g pkgs.", "price": 21.00, "stock": 104, "category_id": cat_grains.id, "supplier_id": sup_exotic.id},
        {"name": "Tunnbröd", "description": "12 - 250 g pkgs.", "price": 9.00, "stock": 61, "category_id": cat_grains.id, "supplier_id": sup_exotic.id},
        {"name": "Guaraná Fantástica", "description": "12 - 355 ml cans", "price": 4.50, "stock": 20, "category_id": cat_beverages.id, "supplier_id": sup_cajun.id},
        {"name": "NuNuCa Nuß-Nougat-Creme", "description": "20 - 450 g glasses", "price": 14.00, "stock": 76, "category_id": cat_confections.id, "supplier_id": sup_grandma.id},
    ]

    for prod_data in products:
        product = Product(**prod_data)
        session.add(product)

    session.commit()
    print("Seed data created successfully!")
    print("\nTest users created:")
    print("  admin@northwind.com / Admin123!")
    print("  manager@northwind.com / Manager123!")
    print("  viewer@northwind.com / Viewer123!")


if __name__ == "__main__":
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    from app.config import settings

    engine = create_engine(settings.DATABASE_URL)
    Session = sessionmaker(bind=engine)
    session = Session()

    try:
        create_seed_data(session)
    except Exception as e:
        session.rollback()
        print(f"Error: {e}")
        raise
    finally:
        session.close()
