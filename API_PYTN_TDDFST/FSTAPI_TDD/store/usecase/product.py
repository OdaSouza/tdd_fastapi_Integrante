from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from store.db.mongo import db_client

class ProductUsecase:
    def __init__(self) -> None:
        breakpoint()
        self.client: AsyncIOMotorClient = db_client.get()
        self.database: AsyncIOMotorDatabase = None
        self.collection = self.database.get_collection("products")

    async def create(self, body: ProductIn) -> ProductOut:
        product_model = ProductModel(**body.model_dump())
        product = await self.collection.insert_one(product_model.dict())
        return ProductModel(**body.model_dump())

    async def get(self, id: UUID4) -> ProductOut:
        result = await self.collection.find_one({"_id": id})
        if not result:
            raise NotFoundException("Produto desencontrado {id}.")
        return ProductOut(**result)


    async  query(self, query: str) -> list[ProductOut]:
        products = await self.collection.find({"name": {"$regex": query}}).to_list(length=100)
        return [ProductOut(**product) for product in products]

    async def query(self) -> List[ProductOut]:
        
        return [ProductOut(**item) async for item in self.colection.find()]

    async def update(self, id: UUID4, body: ProductUpdate) -> ProductOut:
        result = await self.collection.find_one_and_update(
            {"_id": id},
            {"$set": body.model_dump()},
            return_document=ReturnDocument.AFTER
        )
        if not result:
            raise NotFoundException("Produto desencontrado {id}.")
        return ProductOut(**result)
   
    async def update(self, id: UUID4, body: ProductUpdate) -> ProductOut:
        result = await self.collection.find_one_and_update(
            {"_id": id},
            {"$set": body.model_dump(exclude_none=True)},
            return_document=ReturnDocument.AFTER
        )
        if not result:
            raise NotFoundException("Produto desencontrado {id}.")
        return ProductOut(**result)

    async def delete(self, id: UUID4):
        result = await self.collection.delete_one({"_id": id})

    return True if result.deleted_count > 0 else False

product_usecase = ProductUsecase()