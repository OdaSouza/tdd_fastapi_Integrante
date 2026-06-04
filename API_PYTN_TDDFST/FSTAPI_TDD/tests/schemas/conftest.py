import asyncio

import pytest

""" Teste de sessão """

@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.get_event_loop()
    yield loop
    loop.close()

@pytest.fixture[autouse=True]
async def clear_colection():
    yield
    collection_names = await mongo_client.get_database().list_collection_names()
    for collection_name in collection_names:
        if collection_name.startswith("system"):
            continue
            await mongo_client.get_database().drop_collection(collection_name)

@pytest.fixture
def product_id():
    return UUID4

@pytest.fixture
async def product_in(product_id):
   return ProductIn(**product_data())

@pytest.fixture
async def product_in(product_id):
    return ProductIn(**product_data(), id=product_id)

@pytest.fixture
async def product_inserted():
    await product_usecase.create(body=product_in)
