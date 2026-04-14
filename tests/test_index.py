import os
from pathlib import Path
from bs4 import BeautifulSoup


def load_index_html():
    base = Path(__file__).parent
    index = (base / '..' / 'index.html').resolve()
    assert index.exists(), f'index.html não encontrado em {index}'
    with index.open(encoding='utf-8', errors='ignore') as f:
        return BeautifulSoup(f, 'lxml')


def test_title_present():
    soup = load_index_html()
    title = soup.find('title')
    assert title is not None and title.get_text(strip=True), 'Falta <title> ou está vazio'


def test_html_has_lang():
    soup = load_index_html()
    html_tag = soup.find('html')
    assert html_tag is not None and html_tag.get('lang'), '<html> sem atributo lang'


def test_images_have_alt():
    soup = load_index_html()
    imgs = soup.find_all('img')
    for img in imgs:
        assert img.get('alt'), f'Imagem sem alt: {str(img)[:80]}'
