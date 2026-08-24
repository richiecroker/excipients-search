import streamlit as st
import json
import re

data = json.loads(raw_response_text)

def strip_em(text: str) -> str:
    return re.sub(r"</?em>", "", text)

for result in data["value"]:
    product = result["product_name"]
    pl_number = result["pl_number"][0] if result["pl_number"] else None
    substances = result["substance_name"]
    url = result["metadata_storage_path"]
    title = result["title"]

    highlights = [strip_em(h) for h in result["@search.highlights"]["content"]]

    print(f"Product: {product}")
    print(f"PL number: {pl_number}")
    print(f"Substances: {', '.join(substances)}")
    print(f"URL: {url}")
    print()

    # Find the highlight fragment(s) that actually contain section 6.1
    for h in highlights:
        if re.search(r"6\.1\s+List of excipients", h):
            # isolate just the excipients list, up to the next numbered section (6.2)
            match = re.search(
                r"6\.1\s+List of excipients\s*(.*?)\s*6\.2", h, re.S
            )
            if match:
                excipients_block = match.group(1).strip()
                print("Section 6.1 excipients (from highlight):")
                print(excipients_block)
