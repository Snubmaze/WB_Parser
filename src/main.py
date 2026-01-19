from parser import WbParser
from exporter import ExcelExporter
from filters import ProductFilter
import config
import asyncio


async def main():
    parser = WbParser(headers=config.headers)
    products = await parser.run(url=config.url, params=config.query_params)

    exporter = ExcelExporter()
    exporter.export(products, config.CATALOG_FILE)

    product_filter = ProductFilter(config.MIN_RATING, config.MAX_PRICE, config.COUNTRY)
    products_filtered = product_filter.apply(products)
    exporter.export(products_filtered, config.CATALOG_FILE_FILTERED)
    
    
if __name__ == "__main__":
    asyncio.run(main())