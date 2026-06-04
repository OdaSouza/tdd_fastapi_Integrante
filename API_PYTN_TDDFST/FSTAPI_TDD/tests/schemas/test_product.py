def test_schema_validação():
    from store.schemas.product import Product

    product = ProductIn(
        name="Produto Teste",
        description="Descrição do produto teste",
        quantity=10,
        price=10.0,
        in_stock=True
    )

    assert product.name == "Produto Teste"
    assert product.description == "Descrição do produto teste"
    assert product.quantity == 10
    assert product.price == 10.0
    assert product.in_stock is True