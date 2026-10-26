from repository.database import engine, SessionLocal
from repository.schema.schema import Base, Menu
from repository.schema.error_schema import ErrorLog


def create_tables():
    try:
        print("Creating tables...")
        Base.metadata.create_all(bind=engine)
        print("Tables created successfully")

    except Exception as e:
        print("Error creating tables:", e)


def seed_menu_data():
    db = SessionLocal()

    try:
        existing = db.query(Menu).first()

        if existing:
            print("Menu data already exists. Skipping seed.")
            return

        print("Inserting sample menu data...")

        menu_items = [
            Menu(item="Espresso", price=250, tax_percent=5, is_available=True),
            Menu(item="Latte", price=300, tax_percent=5, is_available=True),
            Menu(item="Cappuccino", price=350, tax_percent=5, is_available=True),
            Menu(item="Iced Mocha", price=380, tax_percent=5, is_available=True),
            Menu(item="Americano", price=280, tax_percent=5, is_available=True),
        ]

        db.add_all(menu_items)
        db.commit()

        print("Menu data inserted successfully ☕")

    except Exception as e:
        db.rollback()
        print("Error inserting menu data:", e)

    finally:
        db.close()


def run_migration():
    create_tables()
    seed_menu_data()
