from app.database import engine, Base
from app.models import Bank, Customer, Account, Transaction

print("Creating PayFlow database tables...")
Base.metadata.create_all(bind=engine)
print("Tables created successfully!")