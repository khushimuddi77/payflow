
from app.database import engine, Base

# Import models so SQLAlchemy registers them
from app.models import Bank, Customer, Account

print("Creating PayFlow database tables...")

Base.metadata.create_all(bind=engine)

print("Tables created successfully!")

