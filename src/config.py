url = 'https://www.wildberries.ru/__internal/u-search/exactmatch/ru/common/v18/search'

query = "пальто из натуральной шерсти",

query_params = {
    'ab_testing': 'false',
    'appType': 1,
    'curr': 'rub',
    'dest': -1257786,
    'hide_dtype': '9;11',
    'hide_vflags': 4294967296,
    'inheritFilters': 'false',
    'lang': 'ru',
    'query': query,
    'resultset': 'catalog',
    'sort': 'popular',
    'spp': 30,
    'suppressSpellcheck': 'false'
}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "ru-RU,ru;q=0.9",
    "Accept": "application/json",
    "Referer": "https://www.wildberries.ru/",
    "Cookie": "x_wbaas_token=1.1000.f7c753f4c4844879a1afa8732e98520f.NDV8MTA5LjEyMC4xNTIuMTQ4fE1vemlsbGEvNS4wIChXaW5kb3dzIE5UIDEwLjA7IFdpbjY0OyB4NjQpIEFwcGxlV2ViS2l0LzUzNy4zNiAoS0hUTUwsIGxpa2UgR2Vja28pIENocm9tZS8xNDMuMC4wLjAgU2FmYXJpLzUzNy4zNiBFZGcvMTQzLjAuMC4wfDE3Njk3NzIwMDJ8cmV1c2FibGV8MnxleUpvWVhOb0lqb2lJbjA9fDB8M3wxNzY5MTY3MjAyfDE=.MEUCICwYLrEZSruFGwLoP6zHLgvIwS24YM4gn+/jY2ax8oaZAiEA3zYNofyBpD8Bh0n1EM3iVvFasS1n6GQ1fIrp/Ezp73U=; _wbauid=9666871851768562409; _cp=1"
}

PRODUCT_URL_TEMPLATE = "https://www.wildberries.ru/catalog/{}/detail.aspx"
SELLER_URL_TEMPLATE = "https://www.wildberries.ru/seller/{}"

baskets = {
    "02": range(21, 29),
    "03": range(30, 41),
    "04": range(41, 60),
    "10": range(140, 150),
    "12": range(170, 181),
    "14": range(201, 220),
    "15": range(230, 239),
    "16": range(240, 260),
    "17": range(260, 275),
    "18": range(299, 306),
    "19": range(306, 329),
    "20": range(329, 349),
    "22": range(380, 390),
    "23": range(395, 423),
    "24": range(423, 441),
    "25": range(441, 461),
    "26": range(473, 488),
    "27": range(488, 517),
    "28": range(520, 550),
    "29": range(551, 586),
    "30": range(586, 610),
    "31": range(620, 640),
    "32": range(660, 669),
    "33": range(676, 710),
    "34": range(710, 734),
    "35": range(734, 766),
}


CATALOG_FILE = "catalog.xlsx"
CATALOG_FILE_FILTERED = "catalog_filtered.xlsx"

MIN_RATING = 4.5
COUNTRY = "Россия"
MAX_PRICE = 10_000
