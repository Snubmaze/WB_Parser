import requests
import config
from typing import Optional


class WbParser:
    def __init__(self, headers: dict):
        self.session = requests.Session()
        self.session.headers.update(headers)

    def fetch_products(self, url: str, params: dict) -> Optional[list[dict]]:
        res = self.session.get(url, params=params)

        if res.status_code != 200:
            print(f"Ошибка запроса: {res.status_code}")
            return None

        data = res.json()

        if "products" not in data:
            print("Нет ключа 'products' в ответе")
            return None

        products = data["products"]
        return products
        
        
    def print_products_info(self, product, index):
        print(f"ТОВАР #{index + 1}")
        print(f"Артикул: {product.get("id", "NaN")}")
        print(f"Брэнд: {product.get("brand", "NaN")}")
        print(f"Название: {product.get("name", "NaN")}")
        print(f"Рейтинг: {product.get("reviewRating", "NaN")}")
        print(f"Количество отзывов: {product.get("feedbacks", "NaN")}")
        
        sizes_info = product.get("sizes", [])
        sizes_names = [size["name"] for size in sizes_info]
        print(f"Доступные размеры: {', '.join(sizes_names)}")
        
        price_info = sizes_info[0].get("price", "Nan")
        if price_info != "NaN":
            price = price_info.get("product") / 100
        else: 
            price = "NaN"
        print(f"Цена {price}")

        print(f"Осталось шт. в наличии: {product.get('totalQuantity')}")
        print()

    def run(self, url: str, params: dict, limit: int):
        products = self.fetch_products(url, params)
        
        if products is None:
            return "Не удалось получить список товаров"
        
        print(f"Найдено {len(products)} товаров:")
        for i, product in enumerate(products[:limit]):
            self.print_products_info(product, i)


parser = WbParser(config.headers)
parser.run(config.url, config.query_params, limit=5)

