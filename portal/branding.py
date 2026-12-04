"""Validate portable branding profiles without external dependencies."""
import json
import re
import sys

FIELDS = {"companyName", "productName", "primaryColor", "accentColor", "supportEmail"}

def validate(profile):
    if not isinstance(profile, dict) or set(profile) != FIELDS:
        raise ValueError("Unexpected or missing branding fields")
    for key in ("companyName", "productName"):
        value = profile[key]
        if not isinstance(value, str) or not 1 <= len(value.strip()) <= 100 or any(ord(c) < 32 for c in value):
            raise ValueError("Invalid " + key)
    for key in ("primaryColor", "accentColor"):
        if not isinstance(profile[key], str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", profile[key]):
            raise ValueError("Invalid " + key)
    email = profile["supportEmail"]
    if not isinstance(email, str) or len(email) > 254 or not re.fullmatch(r"[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+", email):
        raise ValueError("Invalid supportEmail")
    return profile

if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as source:
        validate(json.load(source))
    print("Branding profile valid")
