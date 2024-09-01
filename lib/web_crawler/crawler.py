"""
A web crawler, started by jordynfinity and ditto on 8/31/24
"""
import hashlib
import re

import bs4
import requests
from duckduckgo_search import DDGS

from lib.tools.files import change_to_project_root

START_SEARCH = "python".lower()


def extract_links_from_soup(soup):
    """
    https://stackoverflow.com/questions/46490626/getting-all-links-from-a-page-beautiful-soup
    :param soup:
    :return:
    """
    links = []
    for link in soup.find_all('a'):
        href = link.get('href')
        if link and href and href.startswith('http'):
            links.append(href)
    return links
    # One Liner
    return [x for x in [link.get('href') for link in soup.find_all('a')] if x and x.startswith('http')]


def fetch_soup(url):
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:129.0) Gecko/20100101 Firefox/129.0'}
    try:
        response = requests.get(url, headers=headers)
    except Exception as e:
        print(e)
        print(f"Dafuq is {url}")
        return None

    url_hash = hashlib.md5(url.encode('utf-8')).hexdigest()
    if response.status_code == 200:
        try:
            with open(f'tmp/pages/{response.status_code}-{url_hash}.html', 'w', encoding='utf-8') as f:
                f.write(response.text)
        except UnicodeEncodeError:
            print("Wtf is this")

        try:
            return bs4.BeautifulSoup(response.text, 'html.parser')
        except Exception as e:
            print(e)
            print("Wtf is this")
    else:
        try:
            with open(f'tmp/pages/{response.status_code}-{url_hash}.html', 'w', encoding='utf-8') as f:
                f.write(response.text)
        except UnicodeEncodeError:
            print("Wtf is this")
        return None


def search(search_string):
    results = DDGS().text(search_string, safesearch='off', timelimit='y', max_results=100)
    links = [x['href'] for x in results]
    patterns = [
        re.compile(r'^https://geeksforgeeks\.com/.*'),
        re.compile(r'^https://codeacademy\.com/.*'),
        re.compile(r'^https://www\.code\.org/.*')
    ]

    filtered_links = [url for url in links if any(pattern.match(url) for pattern in patterns)]
    return filtered_links
    return links


def crawl():
    to_visit = search(START_SEARCH)
    visited = set()

    for i in range(100):
        if not to_visit:
            break
        url = to_visit.pop(0)
        soup = fetch_soup(url)
        if not soup:
            continue
        new_links = extract_links_from_soup(soup)
        to_visit.extend(new_links)
        print(to_visit)


# This will run when the file is run directly
# but NOT when the file is imported
# it's basically "Script Mode"
if __name__ == '__main__':
    change_to_project_root()
    crawl()
