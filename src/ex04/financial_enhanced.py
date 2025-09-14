#!/usr/bin/env python3
import sys
import httpx
from bs4 import BeautifulSoup


def fetch_financials(ticker, field):
    url = f'https://finance.yahoo.com/quote/{ticker}/financials?p={ticker}'
    headers = {
        'User-Agent': (
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
            'AppleWebKit/537.36 (KHTML, like Gecko) '
            'Chrome/123.0.0.0 Safari/537.36'
        ),
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept': (
            'text/html,application/xhtml+xml,application/xml;'
            'q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8'
        )
    }

    # httpx c автоматическим редиректом
    response = httpx.get(url, headers=headers, timeout=10, follow_redirects=True)
    print("HTTP status:", response.status_code)
    if response.status_code != 200:
        raise Exception("URL not found or request failed!")

    soup = BeautifulSoup(response.text, 'html.parser')
    rows = soup.select('div.row')

    for row in rows:
        title_div = row.find('div', class_='rowTitle')
        if title_div and field.lower() in title_div.get_text(strip=True).lower():
            value_divs = row.find_all('div', class_='column')
            if value_divs and value_divs[0].get_text(strip=True) == title_div.get_text(strip=True):
                value_divs = value_divs[1:]
            result = [title_div.get_text(strip=True)]
            result += [v.get_text(strip=True) for v in value_divs]
            return tuple(result)

    raise Exception("Field not found!")


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python3 financial_enhanced.py <TICKER> <FIELD>")
        sys.exit(1)

    ticker = sys.argv[1]
    field = sys.argv[2]

    try:
        print(fetch_financials(ticker, field))
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
