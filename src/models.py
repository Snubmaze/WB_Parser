from dataclasses import dataclass, field
from typing import List, Dict, Optional
import json


@dataclass
class Product:
    id: int
    name: str
    supplier: str
    supplier_id: Optional[int]
    rating: float
    feedbacks: int
    sizes: List[str] = field(default_factory=list)
    quantities: List[int] = field(default_factory=list)
    prices: List[float] = field(default_factory=list)
    images: List[str] = field(default_factory=list)
    attributes: Dict[str, str] = field(default_factory=dict)
    
    def to_dict(self) -> Dict:
        return {
            "Ссылка на товар": self.product_link,
            "Артикул": self.id,
            "Название": self.name,
            "Цена (по размерам)": ", ".join([str(p) for p in self.prices]),
            "Описание": self.description,
            "Ссылки на изображения": ", ".join(self.images),
            "Все характеристики": json.dumps(self.attributes, ensure_ascii=False),
            "Название селлера": self.supplier,
            "Ссылка на селлера": self.seller_link,
            "Размеры": ", ".join(self.sizes),
            "Остатки": ", ".join([str(q) for q in self.quantities]),
            "Рейтинг": self.rating,
            "Количество отзывов": self.feedbacks
        }
    
    def matches_filters(
        self, 
        min_rating: Optional[float] = None,
        max_price: Optional[float] = None,
        country: Optional[str] = None
    ) -> bool:
        if min_rating is not None and self.rating < min_rating:
            return False
        
        if max_price is not None and self.min_price > max_price:
            return False
        
        if country is not None and country not in str(self.attributes):
            return False
        
        return True