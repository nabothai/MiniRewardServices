from app.core.database import Base, engine
from app.domain.user import User
from app.domain.reward_transaction import RewardTransaction


def create_tables():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    create_tables()
    print("DATABASE TABLES CREATED")