"""Check the seed catalog; this is structural validation, not a quality score."""
import json
from pathlib import Path
import re
from urllib.parse import urlparse

catalog = Path(__file__).resolve().parents[1] / "knowledge" / "recipes.json"
recipes = json.loads(catalog.read_text(encoding="utf-8"))
assert isinstance(recipes, list) and recipes, "expected a nonempty list"
seen = set()
roles = {"motivation", "theory", "framework", "mechanism", "diagnostics", "results"}
fields = ("id", "role", "aim", "composition", "required_evidence", "avoid",
          "source", "locator", "observed_feature", "evidence_basis", "artwork")
for recipe in recipes:
    assert all(isinstance(recipe.get(key), str) and recipe[key].strip() for key in fields), recipe
    key = recipe["id"]
    assert re.fullmatch(r"[a-z]+(?:-[a-z]+)*", key) and key not in seen, key
    seen.add(key)
    assert recipe["role"] in roles, key
    parsed = urlparse(recipe["source"])
    assert parsed.scheme == "https" and parsed.netloc, key
    assert recipe["artwork"].startswith("reference link only"), key
print(f"Validated {len(seen)} recipes.")
