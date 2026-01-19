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

        return data["products"]
        
    def find_basket(self, product_id: int) -> Optional[str]:
        part = product_id // 1000
        vol = part // 100
        product_id_cut = product_id // 1000000

        for basket, basket_range in config.baskets.items():
            if product_id_cut in basket_range:
                return basket
        
        for basket in range(1, 51):
            basket_str = f"{basket:02d}"
            url = f"https://basket-{basket_str}.wbbasket.ru/vol{vol}/part{part}/{product_id}/images/big/1.webp"
    
            try:
                res = self.session.head(url, timeout=2)
                if res.status_code == 200:
                    return basket_str
            except:
                continue
        
        return None

    def build_image_urls(self, product_id: int, pics_count: int, basket: str) -> list[str]:
        part = product_id // 1000
        vol = part // 100
        
        return [
            f"https://basket-{basket}.wbbasket.ru/vol{vol}/part{part}/{product_id}/images/big/{i}.webp"
            for i in range(1, pics_count + 1)
        ]
    
    def extract_country(self, options: list) -> str:
        if not options or options[-1].get("group_name") != "Дополнительная информация":
            return "Не указана"
        
        for opt in options[-1].get("options", []):
            if opt.get("name") == "Страна производства":
                return opt.get("value", "Не указана")
        
        return "Не указана"
    
    def parse_price(self, sizes_info: list) -> Optional[float]:
        if not sizes_info:
            return None
        
        price_info = sizes_info[0].get("price")
        if price_info:
            return price_info.get("product") / 100
        
        return None
    
    def fetch_card_data(self, product_id: int, basket: str) -> Optional[dict]:
        part = product_id // 1000
        vol = part // 100
        url = f"https://basket-{basket}.wbbasket.ru/vol{vol}/part{part}/{product_id}/info/ru/card.json"
        
        res = self.session.get(url)
        
        if res.status_code != 200:
            print(f"Ошибка загрузки карточки товара {product_id}: {res.status_code}")
            return None
        
        return res.json()
    
    def build_product_data(self, product: dict, basket: Optional[str], card_data: Optional[dict]) -> dict:
        product_id = product.get("id")
        sizes_info = product.get("sizes", [])
        sizes_names = [size["name"] for size in sizes_info]
        seller_id = product.get("supplierId")
        pics_count = product.get("pics", 0)
        price = self.parse_price(sizes_info)
        
        options = card_data.get("grouped_options") if card_data else None
        description = card_data.get("description") if card_data else None
        country = self.extract_country(options) if options else "Не указана"
        images = self.build_image_urls(product_id, pics_count, basket) if basket else []
        
        return {
            "Ссылка на товар": config.PRODUCT_URL_TEMPLATE.format(product_id),
            "Артикул": product_id,
            "Название": product.get("name"),
            "Цена": price,
            "Описание": description,
            "Ссылки на изображения": ", ".join(images),
            "Характеристики": options,
            "Название селлера": product.get("brand"),
            "Ссылка на селлера": config.SELLER_URL_TEMPLATE.format(seller_id) if seller_id else None,
            "Страна производства": country,
            "Размеры": ", ".join(sizes_names),
            "Остатки по товару": product.get("totalQuantity"),
            "Рейтинг": product.get("reviewRating"),
            "Количество отзывов": product.get("feedbacks"),
        }
    
    def fetch_product_details(self, product: dict) -> dict:
        product_id = product.get("id")
        basket = self.find_basket(product_id)
        
        if not basket:
            print(f"Не удалось найти basket для товара {product_id}")
            return self.build_product_data(product, None, None)
        
        card_data = self.fetch_card_data(product_id, basket)
        return self.build_product_data(product, basket, card_data)

    def run(self, url: str, params: dict, limit: int = None) -> list[dict]:
        products_catalog = self.fetch_products(url, params)
        
        if products_catalog is None:
            print("Не удалось получить список товаров")
            return []
        
        if limit is not None:
            products_catalog = products_catalog[:limit]
        
        products = []
        for product in products_catalog:
            product_data = self.fetch_product_details(product)
            if product_data:
                products.append(product_data)
        
        return products
