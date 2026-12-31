"""Makes the WhatsApp picture card and link page (p/F1.html) for every product.
Run again after changing SITE or any product in index.html:  python make_share.py"""
import html, pathlib, re
from PIL import Image

page = pathlib.Path("index.html")
s = page.read_text(encoding="utf-8")
site = re.search(r'const SITE = "(.*?)"', s)[1].rstrip("/")
items = re.findall(r'\["(\w+)","([^"]*)","[^"]*","([^"]*)"\]', s)
assert items and len({i[0] for i in items}) == len(items), "no products found, or two share a code"

# keep the home page's own card on the same address
s = re.sub(r'(og:url" content=")[^"]*', rf"\g<1>{site}/", s)
s = re.sub(r'(og:image" content=")[^"]*', rf"\g<1>{site}/images/share.jpg", s)
page.write_text(s, encoding="utf-8", newline="\n")

pathlib.Path("p").mkdir(exist_ok=True)
logo = Image.open("images/share.jpg").crop((140, 60, 1070, 365)).resize((500, 164))
for code, name, photo in items:
    card = Image.new("RGB", (1200, 630), "#B3124F")
    card.paste(Image.open(f"images/{photo}.webp").convert("RGB").resize((630, 630)), (0, 0))
    card.paste(logo, (665, 233))
    card.save(f"p/{code}.jpg", quality=84)
    pathlib.Path(f"p/{code}.html").write_text(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(name)} | Yarnish</title>
<meta property="og:type" content="website">
<meta property="og:site_name" content="Yarnish">
<meta property="og:title" content="{html.escape(name)} | Yarnish">
<meta property="og:description" content="Handmade crochet from Alirajpur. Design code {code}.">
<meta property="og:url" content="{site}/p/{code}.html">
<meta property="og:image" content="{site}/p/{code}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<script>location.replace("../#{code}")</script>
</head><body><a href="../#{code}">See {html.escape(name)} on Yarnish</a></body></html>
""", encoding="utf-8", newline="\n")
print(len(items), "cards made for", site)
