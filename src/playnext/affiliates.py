from urllib.parse import quote_plus

def amazon_search_url(title: str, year: int | None, tag: str) -> str:
    q = f"{title} board game{'' if year is None else f' {year}'}"
    return f"https://www.amazon.com/s?k={quote_plus(q)}&tag={tag}"

def ebay_search_url(title: str, year: int | None) -> str:
    q = f"{title} board game{'' if year is None else f' {year}'}"
    return f"https://www.ebay.com/sch/i.html?_nkw={quote_plus(q)}"
