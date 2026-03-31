#!/usr/bin/env python3
"""
Script to validate and find winery websites
"""
import os
import re
import json
from pathlib import Path

# Directory containing markdown files
WIKI_DIR = Path("/Users/dtong/Documents/Wineries/wiki_markdown")

# Files to exclude (not winery pages)
EXCLUDE_FILES = {
    "Wineries.md", "People.md", "Vineyards.md", "Acreage.md",
    "Almond-Champagne.md", "historical-wineries.md"
}

def parse_winery_file(filepath):
    """Parse a winery markdown file and extract relevant information."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Extract winery name from first heading
    name_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
    name = name_match.group(1).strip() if name_match else filepath.stem

    # Extract address
    address_match = re.search(r'\|\s*Address\s*\|\s*(.+?)\s*\|', content, re.IGNORECASE)
    address = address_match.group(1).strip() if address_match else ""

    # Extract website
    website_match = re.search(r'\|\s*Web\s*Site\s*\|\s*(.+?)\s*\|', content, re.IGNORECASE)
    website = ""
    if website_match:
        website_text = website_match.group(1).strip()
        # Extract URL from markdown link if present
        url_match = re.search(r'\[.*?\]\((https?://[^\)]+)\)', website_text)
        if url_match:
            website = url_match.group(1)
        elif website_text and website_text != '':
            # Plain text URL
            plain_url = re.search(r'(https?://\S+)', website_text)
            if plain_url:
                website = plain_url.group(1)

    # Extract ABC license status
    abc_match = re.search(r'\|\s*CA\s*ABC\s*License\s*\|\s*(.+?)\s*\|', content, re.IGNORECASE)
    abc_status = abc_match.group(1).strip() if abc_match else ""
    has_active_abc = "Active" in abc_status

    return {
        "name": name,
        "filename": filepath.name,
        "address": address,
        "website": website,
        "has_website": bool(website),
        "abc_status": abc_status,
        "has_active_abc": has_active_abc
    }

def get_wineries_from_directory():
    """Get all winery files and parse their information."""
    wineries = []

    for md_file in WIKI_DIR.glob("*.md"):
        if md_file.name in EXCLUDE_FILES:
            continue

        try:
            winery_info = parse_winery_file(md_file)
            wineries.append(winery_info)
        except Exception as e:
            print(f"Error processing {md_file.name}: {e}")

    return wineries

def get_status_from_wineries_md(winery_name):
    """Get the status emoji from Wineries.md for a given winery."""
    wineries_file = WIKI_DIR / "Wineries.md"
    with open(wineries_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Look for the winery name in the directory
    # Pattern: - [WINERY NAME](link) STATUS
    pattern = rf'-\s*\[{re.escape(winery_name)}\].*?\s+(✅|🟢|🟡|⚫|🔴|❓)'
    match = re.search(pattern, content)

    if match:
        return match.group(1)
    return None

def main():
    print("Scanning winery files...")
    wineries = get_wineries_from_directory()

    print(f"Found {len(wineries)} winery files")

    # Categorize wineries
    with_websites = [w for w in wineries if w['has_website']]
    without_websites = [w for w in wineries if not w['has_website']]
    active_abc = [w for w in wineries if w['has_active_abc']]

    print(f"\nWineries with websites: {len(with_websites)}")
    print(f"Wineries without websites: {len(without_websites)}")
    print(f"Wineries with active ABC licenses: {len(active_abc)}")

    # Get status from Wineries.md for prioritization
    for winery in wineries:
        winery['status_emoji'] = get_status_from_wineries_md(winery['name'])

    # Prioritize: Active ABC license or active status
    priority_wineries = [
        w for w in wineries
        if w['has_active_abc'] or w['status_emoji'] in ['🟢', '🟡']
    ]

    print(f"\nPriority wineries (active ABC or active status): {len(priority_wineries)}")

    # Save data for processing
    output = {
        "total": len(wineries),
        "with_websites": len(with_websites),
        "without_websites": len(without_websites),
        "priority_count": len(priority_wineries),
        "wineries": wineries,
        "priority_wineries": priority_wineries[:50]  # First 50 priority wineries
    }

    output_file = WIKI_DIR / "winery_scan_results.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"\nResults saved to: {output_file}")

    # Print sample of wineries needing websites
    print("\n=== Sample: Priority wineries without websites ===")
    priority_without = [w for w in priority_wineries if not w['has_website']][:10]
    for w in priority_without:
        print(f"- {w['name']} ({w['status_emoji']}) - {w['address']}")

    print("\n=== Sample: Priority wineries with websites (to validate) ===")
    priority_with = [w for w in priority_wineries if w['has_website']][:10]
    for w in priority_with:
        print(f"- {w['name']} ({w['status_emoji']}) - {w['website']}")

if __name__ == "__main__":
    main()
