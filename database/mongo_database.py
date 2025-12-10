from pydantic import BaseModel
from typing import Any, List
from beanie import PydanticObjectId


class DatabaseMongo:
    def __init__(self, model):
        self.model = model

    # CREATE
    async def save(self, document) -> None:
        await document.create()
        return

    # READ - get by id
    async def get(self, id: str) -> Any:
        try:
            doc = await self.model.get(PydanticObjectId(id))
            return doc
        except:
            return None

    # READ - get all
    async def get_all(self) -> List[Any]:
        docs = await self.model.find_all().to_list()
        return docs

    # UPDATE
    async def update(self, id: str, body: BaseModel) -> Any:
        doc_id = PydanticObjectId(id)
        des_body = body.dict()
        # Убираем None значения
        des_body = {k: v for k, v in des_body.items() if v is not None}
        update_query = {"$set": {
            field: value for field, value in des_body.items()
        }}
        doc = await self.get(id)
        if not doc:
            return False
        await doc.update(update_query)
        return doc

    # DELETE
    async def delete(self, id: str) -> bool:
        doc = await self.get(id)
        if not doc:
            return False
        await doc.delete()
        return True