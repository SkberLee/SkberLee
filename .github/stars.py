import json
import re
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree

url = "https://api.github.com/users/SkberLee/starred?sort=created&direction=desc&per_page=10"
with urlopen(url, timeout=25) as response:
    repos = json.load(response)

links = []
for repo in repos:
    name = repo["full_name"]
    if repo["private"] or name.lower().startswith("skberlee/"):
        continue
    if re.fullmatch(r"[\w.-]+/[\w.-]+", name):
        links.append(f"- [{name}](https://github.com/{name})")
    if len(links) == 3:
        break

path = Path("README.md")
text = path.read_text(encoding="utf8")
before, rest = text.split("<!-- stars -->")
_, after = rest.split("<!-- /stars -->")
text = before + "<!-- stars -->\n" + "\n".join(links) + "\n<!-- /stars -->" + after
if Path("snake.svg").exists():
    if not ElementTree.parse("snake.svg").getroot().tag.endswith("svg"):
        raise ValueError("Invalid contribution SVG")
    text = text.replace("<!-- snake -->", '<img width="100%" src="./snake.svg" alt="贪吃蛇穿过我的 GitHub 贡献图">')
path.write_text(text, encoding="utf8")
