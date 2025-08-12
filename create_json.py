import os
import json

IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'}

all_categories = []

for folder in os.listdir('.'):
    if os.path.isdir(folder):
        items = []
        for filename in os.listdir(folder):
            ext = os.path.splitext(filename)[1].lower()
            if ext in IMAGE_EXTENSIONS:
                items.append({
                    "id": filename,
                    "link": os.path.join(folder, filename)
                })
        data = {
            "category": folder,
            "items": items
        }
        all_categories.append(data)

with open("all_categories.json", "w", encoding="utf-8") as f:
    json.dump(all_categories, f, indent=4, ensure_ascii=False)