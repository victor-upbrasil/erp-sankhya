#!/usr/bin/env python3
import sys
import os
from pathlib import Path
from bs4 import BeautifulSoup
import argparse


def collect_html_files(root: Path):
    return list(root.glob('*.html'))


def validate_html_file(path: Path):
    errors = []
    with path.open(encoding='utf-8', errors='ignore') as f:
        soup = BeautifulSoup(f, 'lxml')

    # html lang
    html_tag = soup.find('html')
    if html_tag is None:
        errors.append('Sem <html> root')
    else:
        lang = html_tag.get('lang')
        if not lang:
            errors.append('<html> sem atributo lang')

    # title
    title = soup.find('title')
    if title is None or not title.get_text(strip=True):
        errors.append('Sem <title> ou título vazio')

    # images alt
    for img in soup.find_all('img'):
        if not img.get('alt'):
            errors.append(f"Imagem sem alt: {str(img)[:60]}")

    # duplicate ids
    ids = [tag.get('id') for tag in soup.find_all(attrs={'id': True})]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        errors.append(f'IDs duplicados: {", ".join(dup)}')

    return errors


def run_validations(root: Path):
    html_files = collect_html_files(root)
    all_errors = {}
    for f in html_files:
        errs = validate_html_file(f)
        if errs:
            all_errors[str(f.name)] = errs

    if not html_files:
        print('Nenhum arquivo .html encontrado.')
        return 1

    if not all_errors:
        print('Validação HTML: nenhum problema encontrado ✔')
        return 0

    print('Validação HTML: problemas encontrados:')
    for fname, errs in all_errors.items():
        print(f'- {fname}:')
        for e in errs:
            print(f'    - {e}')
    return 2


def run_pytest(root: Path):
    # Run pytest programmatically so users only run this single script
    import pytest
    cwd = os.getcwd()
    os.chdir(str(root))
    try:
        print('\nIniciando testes pytest…')
        res = pytest.main(['-q'])
        return res
    finally:
        os.chdir(cwd)


def main():
    parser = argparse.ArgumentParser(description='Ler código, validar e executar testes.')
    parser.add_argument('--no-tests', action='store_true', help='Executar validação sem rodar os testes')
    args = parser.parse_args()

    root = Path(__file__).parent
    print(f'Diretório de trabalho: {root}\n')

    vcode = run_validations(root)
    if vcode != 0:
        print('\nErros de validação detectados. Corrija-os antes de prosseguir.')
    else:
        print('\nValidação concluída sem erros.')

    if not args.no_tests:
        tcode = run_pytest(root)
        if tcode == 0:
            print('\nTodos os testes passaram ✔')
        else:
            print(f'\nAlguns testes falharam (exit code {tcode}).')
        return 0 if (vcode == 0 and tcode == 0) else 3
    return vcode


if __name__ == '__main__':
    sys.exit(main())
