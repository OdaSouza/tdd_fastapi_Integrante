from store.usecase.product import product_usecase
from tests.factories import product_data

async def test_usecase_should_return_sucess():
    result = await product_usecase.create(body=product_in)

     assert isinstance(result, ProductOut)
    assert result.name == "Iphone 14 Pro Max"

async def test_usecases_get_should_return_sucess():
    result = await product_usecase.get(product_id=product_id)
    
    assert isinstance(result, ProductOut)
    assert result.name == "Iphone 14 Pro Max"

async def test_usecases_get_should_not_found():
    with pytest.raises(Exception) as err:
        await product_usecase.get(product_id=product_id)

    breackpoint()
    assert str(err.value) == "Produto desencontrado."
    assert err.value.args[0] == "Produto desencontrado."

async def test_usecases_query_should_return_sucess():
    result = await product_usecase.query(query="Iphone")
    
    assert isinstance(result, list)
    assert len(result) > 0

async def test_usecases_update_should_return_sucess(product_id, product_up):
    result = await product_usecase.update(product_id=product_id, body=product_up)
    
    assert isinstance(result, ProductOut)
    assert result.name == "Iphone 14 Pro Max"


async def test_usecases_delete_should_return_sucess(product_id, product_up):
    result = await product_usecase.delete(product_id=product_id)

    assert result is True
async def test_usecases_delete_should_return_not_found(product_id, product_up):
    result = await product_usecase.delete(product_id=product_id)

    assert [
        err.value.message
        == "Product not found with filter: {'_id': UUID('00000000-0000-0000-0000-000000000000')}"
    ]

