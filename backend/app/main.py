# FastAPI application startup, middleware, and router registration are defined here for one clear entry point.
import logging 
from contextlib import asynccontextmanager 
 
from fastapi import FastAPI 
from fastapi.middleware.cors import CORSMiddleware 
 
from .database import Base, engine 
from .routes import meetings, tasks, users 
 
logging.basicConfig(level=logging.INFO) 
 
 
@asynccontextmanager 
async def lifespan(_: FastAPI): 
    Base.metadata.create_all(bind=engine) 
    yield 
 
 
app = FastAPI( 
    title='Axiom MOM Task Tracker API', 
    version='0.1.0', 
    lifespan=lifespan, 
) 
 
app.add_middleware( 
    CORSMiddleware, 
    allow_origins=['*'], 
    allow_credentials=True, 
    allow_methods=['*'], 
    allow_headers=['*'], 
) 
 
app.include_router(meetings.router) 
app.include_router(meetings.upload_router) 
app.include_router(tasks.router) 
app.include_router(users.router) 
 
 
@app.get('/', tags=['health']) 
def read_root() -> dict[str, str]: 
    return {'message': 'Axiom MOM Task Tracker API is running'}
