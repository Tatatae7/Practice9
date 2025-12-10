from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from database.mongo_connection import MongoSettings 
from routes.events_mongo import event_router_mongo
from routes.users_mongo import user_router_mongo
import uvicorn

# Инициализация настроек MongoDB
mongo_settings = MongoSettings()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup - инициализируем MongoDB
    await mongo_settings.initialize_database()
    yield
    # Shutdown

app = FastAPI(lifespan=lifespan)

# Регистрируем маршруты MongoDB
app.include_router(event_router_mongo, prefix="/event")
app.include_router(user_router_mongo, prefix="/user")

@app.get("/")
async def home():
    return RedirectResponse(url="/event/")

if __name__ == '__main__':
    uvicorn.run("main_mongo:app", host="0.0.0.0", port=8080, reload=True)