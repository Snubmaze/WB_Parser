from typing import List, Dict, Optional


class ProductFilter:
    def __init__(
        self,
        min_rating: Optional[float] = None,
        max_price: Optional[float] = None,
        country: Optional[str] = None
    ):
        self.min_rating = min_rating
        self.max_price = max_price
        self.country = country
    
    def is_matching_rating(self, product: Dict) -> bool:
        if self.min_rating is None:
            return True
        
        product_rating = product.get("Рейтинг")
        if product_rating is None:
            return False
        
        return self.min_rating <= product_rating

    def is_matching_price(self, product: Dict) -> bool:
        if self.max_price is None:
            return True
        
        product_price = product.get("Цена")
        if product_price is None:
            return False
        
        return self.max_price > product_price
    
    def is_matching_country(self, product: Dict) -> bool:
        if self.country is None:
            return True
        
        product_country = product.get("Страна производства")
        if product_country is None:
            return False
        
        return self.country.lower() == product_country.lower()
    
    def is_matching(self, product: Dict) -> bool:
        return (
            self.is_matching_country(product) and
            self.is_matching_price(product) and
            self.is_matching_rating(product)
        )
    
    def apply(self, products: List[dict]) -> List[dict]:
        return [prod for prod in products if self.is_matching(prod)]


    
    


        
