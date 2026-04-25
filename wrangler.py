from bs4 import BeautifulSoup

with open(path) as f:
    html = f.read()
    soup = BeautifulSoup(html, 'html.parser')


print(soup.prettify())
    