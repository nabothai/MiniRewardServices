from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.database import Base


TEST_DATABASE_URL = (
    "postgresql://postgres:naboth@localhost:5432/"
    "minirewardservices_test"
)


test_engine = create_engine(TEST_DATABASE_URL)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)