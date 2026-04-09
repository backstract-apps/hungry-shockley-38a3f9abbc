

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-3f4e82de69b740f28fc563a9d54ca6da-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU3MTI4MTksInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ3MGJiLTMzMDEtNzZjZS1iODIyLWZhZGZiNTAxM2Q1OCJdfSwicnciOnsibnMiOlsiMDE5ZDcwYmItMzMwMS03NmNlLWI4MjItZmFkZmI1MDEzZDU4Il19fSwicmlkIjoiYmMwZjUxMjMtZjljYi00NTlhLWJjY2ItMzNhMjM5M2RjOGVkIn0.KW1AmRMfFP8CSdUdVSt3fUiocreXtZQUIs-x4fy260cfvX7rZoIGKJTlWuiiigZEZ6izIaQA9UrQ0vgLo1i1Cw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

