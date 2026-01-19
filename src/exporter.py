import pandas as pd
from typing import List, Protocol
from models import Product


class Exporter(Protocol):    
    def export(self, products: List[Product], filepath: str) -> None:
        pass


class ExcelExporter:    
    def export(self, products: List[Product], filepath: str) -> None:
        if not products:
            print(f"Нет данных для экспорта в {filepath}")
            return
        
        try:
            df = pd.DataFrame(products)
            df.to_excel(filepath, index=False)
            print(f"Экспортировано {len(products)} товаров в {filepath}")
        except Exception as e:
            print(f"Ошибка экспорта в {filepath}: {e}")
