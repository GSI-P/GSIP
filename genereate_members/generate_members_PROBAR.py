#!/usr/bin/env python3
from pathlib import Path
import html

folder = Path(__file__).parent

# ----------------------------------------------------------------------
# Read one profile
# ----------------------------------------------------------------------
def read_profile(txtfile):
    data = {}

    with open(txtfile, encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            if not line or ":" not in line:
                continue

            k, v = line.split(":", 1)
            data[k.strip().lower()] = v.strip()

    stem = txtfile.stem

    for ext in [".png", ".jpg", ".jpeg"]:
        img = folder / (stem + ext)
        if img.exists():
            data["image"] = img.name
            break
    else:
        data["image"] = "no_pic.png"

    return data


profiles = []

for txt in sorted(folder.glob("*.txt")):
    profiles.append(read_profile(txt))

# ----------------------------------------------------------------------
# HTML
# ----------------------------------------------------------------------

cards = ""

for p in profiles:

    name = html.escape(p.get("name", ""))
    position = html.escape(p.get("position", ""))
    institution = html.escape(p.get("institution", ""))
    email = html.escape(p.get("email", ""))
    webpage = p.get("webpage", "")
    scholar = p.get("scholar", "")
    orcid = p.get("orcid", "")
    bio = html.escape(p.get("bio", ""))

    extra = ""

    if institution:
        extra += f'<p><strong>Institution:</strong> {institution}</p>\n'

    if email:
        extra += f'<p><strong>Email:</strong> <a href="mailto:{email}">{email}</a></p>\n'

    if webpage:
        extra += f'<p><strong>Web:</strong> <a href="{webpage}" target="_blank">Website</a></p>\n'

    if scholar:
        extra += f'<p><strong>Google Scholar:</strong> <a href="{scholar}" target="_blank">Profile</a></p>\n'

    if orcid:
        extra += f'<p><strong>ORCID:</strong> <a href="{orcid}" target="_blank">{orcid}</a></p>\n'

    if bio:
        extra += f'<p>{bio}</p>\n'

    cards += f"""
<div class="member-card">
    <img src="{p['image']}" alt="{name}">
    <div class="member-info">
        <h3>{name}</h3>
        <h4>{position}</h4>
        {extra}
    </div>
</div>

"""

html_page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>People</title>

<style>

body {{
    font-family: Arial, Helvetica, sans-serif;
    max-width:1200px;
    margin:auto;
    padding:40px;
    background:#fafafa;
}}

h1 {{
    text-align:center;
    margin-bottom:40px;
}}

.member-card {{
    display:flex;
    gap:24px;
    background:white;
    border-radius:10px;
    padding:20px;
    margin-bottom:24px;
    box-shadow:0 2px 8px rgba(0,0,0,.08);
}}

.member-card img {{
    width:180px;
    height:180px;
    object-fit:cover;
    border-radius:10px;
}}

.member-info {{
    flex:1;
}}

.member-info h3 {{
    margin:0;
}}

.member-info h4 {{
    margin-top:5px;
    color:#555;
    font-weight:normal;
}}

.member-info p {{
    margin:8px 0;
}}

</style>

</head>

<body>

<h1>People</h1>

{cards}

</body>
</html>
"""

outfile = folder / "people.html"

with open(outfile, "w", encoding="utf-8") as f:
    f.write(html_page)

print("Generated:", outfile)