

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d2ef44557a1b40199e6c9d0d18416428-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njc0NTc2NzgsInAiOnsicm9hIjp7Im5zIjpbImIzMjgzOTdiLWNiNTctNDAyNC1hYzgyLTU2MzZmMWJjZGM1MyJdfSwicnciOnsibnMiOlsiYjMyODM5N2ItY2I1Ny00MDI0LWFjODItNTYzNmYxYmNkYzUzIl19fSwicmlkIjoiMmQ3YjJhMjItNjBmOS00MGFlLWJkMzAtMTVmM2JmYjJmYTE2In0.7LthyyIjynWg-x0C0o3KfWm-_UG_F4Nc9Hk0MVjgW45uDoV3UYEtIHpKUbeYL6tH31-it57m2qi1bxGiPZXfDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

