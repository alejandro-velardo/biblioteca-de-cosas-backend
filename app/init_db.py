from app.database import engine, Base
from app.models import User

# Crea todas las tablas
Base.metadata.create_all(bind=engine)
print("✅ DB initialised correctly")
