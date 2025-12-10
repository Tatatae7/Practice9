from fastapi import APIRouter, HTTPException, status
from database.mongo_database import DatabaseMongo
from models.events_mongo import EventMongo, EventUpdateMongo
from typing import List

event_router_mongo = APIRouter(tags=["Events MongoDB"])
event_database_mongo = DatabaseMongo(EventMongo)

# READ ALL
@event_router_mongo.get("/", response_model=List[EventMongo])
async def retrieve_all_events() -> List[EventMongo]:
    events = await event_database_mongo.get_all()
    return events

# READ ONE
@event_router_mongo.get("/{id}")
async def retrieve_event(id: str) -> EventMongo:
    event = await event_database_mongo.get(id)
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event with supplied ID does not exist"
        )
    return event

# CREATE
@event_router_mongo.post("/new")
async def create_event(body: EventMongo) -> dict:
    await event_database_mongo.save(body)
    return {"message": "Event created successfully"}

# UPDATE
@event_router_mongo.put("/{id}")
async def update_event(id: str, body: EventUpdateMongo) -> EventMongo:
    updated_event = await event_database_mongo.update(id, body)
    if not updated_event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event with supplied ID does not exist"
        )
    return updated_event

# DELETE
@event_router_mongo.delete("/{id}")
async def delete_event(id: str) -> dict:
    success = await event_database_mongo.delete(id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event with supplied ID does not exist"
        )
    return {"message": "Event deleted successfully."}