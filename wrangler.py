from bs4 import BeautifulSoup
from pathlib import Path
from collections import Counter



path = Path("C:\\Users\\Colin\\Documents\\Seaburg_Survey.xml")

with open(path) as f:
    html = f.read()
    soup = BeautifulSoup(html, 'html.parser')

tags = [tag.name for tag in soup.find_all()]
counts = Counter(tags)
print(soup.prettify())


for tag, count in counts.items():
    print(tag, count)
    


