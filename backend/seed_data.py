
import random
from decimal import Decimal
from faker import Faker

from app.database import SessionLocal
from app.models import Bank, Customer, Account

fake = Faker("en_IN")
random.seed(42)
Faker.seed(42)

# Number of customers to generate
TOTAL_CUSTOMERS = 1000

banks_data = [
    {"name": "PayFlow National Bank", "code": "PFNB"},
    {"name": "PayFlow Commercial Bank", "code": "PFCB"},
    {"name": "PayFlow Digital Bank", "code": "PFDB"},
]


def generate_data():

    db = SessionLocal()

    try:
        # Avoid accidentally inserting duplicate seed data
        if db.query(Bank).first():
            print("Seed data already exists. Skipping.")
            return

        print("Creating banks...")

        banks = [
            Bank(
                name=bank["name"],
                code=bank["code"],
                country="India",
                status="ACTIVE"
            )
            for bank in banks_data
        ]

        db.add_all(banks)
        db.flush()

        print("Creating customers and accounts...")

        customers = []
        accounts = []

        for i in range(1, TOTAL_CUSTOMERS + 1):

            bank = random.choice(banks)

            customer = Customer(
                full_name=fake.name(),
                email=f"customer{i}@payflow-demo.test",
                phone=str(7000000000 + i),
                bank_id=bank.id,
                status="ACTIVE"
            )

            customers.append(customer)

            # Each customer gets 1 to 3 accounts
            number_of_accounts = random.randint(1, 3)

            for j in range(number_of_accounts):

                account = Account(
                    account_number=f"PF{100000000000 + i * 10 + j}",
                    customer_id=None,
                    account_type=random.choice(
                        ["SAVINGS", "CURRENT"]
                    ),
                    balance=Decimal(
                        str(random.randint(1000, 500000))
                    ),
                    currency="INR",
                    status="ACTIVE"
                )

                accounts.append((customer, account))

            if i % 100 == 0:
                print(f"Generated {i} customers...")

        # Insert customers first to obtain their IDs
        db.add_all(customers)
        db.flush()

        # Connect accounts to their customers
        for customer, account in accounts:
            account.customer_id = customer.id

        db.add_all([account for _, account in accounts])

        db.commit()

        print("\nPayFlow seed data created successfully!")
        print(f"Banks: {len(banks)}")
        print(f"Customers: {len(customers)}")
        print(f"Accounts: {len(accounts)}")

    except Exception as error:
        db.rollback()
        print("Error generating data:", error)
        raise

    finally:
        db.close()


if __name__ == "__main__":
    generate_data()

