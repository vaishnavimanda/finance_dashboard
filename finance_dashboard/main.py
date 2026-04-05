from fastapi import FastAPI
from database import Base, engine
from routes import records, dashboard

app = FastAPI()

# Create tables
Base.metadata.create_all(bind=engine)

# Include routes
app.include_router(routes_record, prefix="/records")
app.include_router(router_dashboard, prefix="/dashboard")