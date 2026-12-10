"""Sprawdza zachowanie Grafta dla przypadków potrzebnych w aplikacji."""
import os
import time

from graft_maven_pl_inzynierka_product_prototype.graft_config import GraftConfig
from graft_maven_pl_inzynierka_product_prototype.shop.product import Product
from graft_maven_pl_inzynierka_product_prototype.shop.product_service import ProductService

GraftConfig.host = os.environ.get("PRODUCTS_WS", "ws://produkty:80/ws")


def case(name, fn):
    start = time.perf_counter()
    try:
        out = f"OK    {fn()!r}"
    except BaseException as e:
        out = f"BLAD  {type(e).__module__}.{type(e).__name__}: {str(e)[:300]!r}"
    print(f">> {name:32} {(time.perf_counter() - start) * 1000:8.1f} ms  {out}", flush=True)


def fields(p):
    return (p.get_id(), p.get_name(), p.get_price(), p.get_stock())


p = None


def first_get():
    global p
    p = ProductService.get_product(1)
    return fields(p)


case("get_product(1) + 4 gettery", first_get)
for _ in range(3):
    case("pojedynczy getter", lambda: p.get_price())
case("get_product(999) brak", lambda: ProductService.get_product(999))
case("reserve_stock(1, 3)", lambda: ProductService.reserve_stock(1, 3))
case("stan po rezerwacji (nowy get)", lambda: ProductService.get_product(1).get_stock())
case("stan w starej referencji", lambda: p.get_stock())
case("reserve_stock(1, 1000)", lambda: ProductService.reserve_stock(1, 1000))
case("list_products()", lambda: ProductService.list_products())
case("list_products_as_array()", lambda: [fields(x) for x in ProductService.list_products_as_array()])
case("create_product(Product)", lambda: ProductService.create_product(Product(3, "Monitor", 899.0, 2)))
case("get_product(3)", lambda: fields(ProductService.get_product(3)))
os._exit(0)
