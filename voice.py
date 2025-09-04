import os
import re
import requests

url = "https://genshin-impact.fandom.com/wiki/Raiden_Shogun/Voice-Overs"
save_dir = "RaidenShogun_wavs"
os.makedirs(save_dir, exist_ok=True)

# Get page HTML
html = requests.get(url).text

# Regex to find all .ogg links
ogg_links = re.findall(r"https://static.wikia.nocookie.net/gensin-impact/images/[^\s\"']+\.ogg", html)

count = 0
for link in ogg_links:
    file_name = os.path.join(save_dir, f"raiden_{count}.ogg")
    r = requests.get(link)
    with open(file_name, "wb") as f:
        f.write(r.content)
    print(f"✅ Downloaded: {file_name}")
    count += 1

print(f"\n🎉 Done! Downloaded {count} Raiden Shogun voice files.")
