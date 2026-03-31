#!/usr/bin/env python3
"""
Process and track website validation results
"""
import json
from pathlib import Path
from datetime import datetime

WIKI_DIR = Path("/Users/dtong/Documents/Wineries/wiki_markdown")

# Load scan results
with open(WIKI_DIR / "winery_scan_results.json", 'r') as f:
    data = json.load(f)

# Manual tracking of results from web searches
results = {
    "validation_date": datetime.now().isoformat(),
    "found_websites": [],
    "validated_websites": [],
    "invalid_websites": [],
    "not_found": [],
    "notes": []
}

# Add found websites from searches
results["found_websites"].append({
    "name": "Private Vine Wines",
    "filename": "PRIVATE-VINE-WINES.md",
    "website": "https://privatevinewines.com/",
    "status": "✅",
    "address": "815 Almar Ave, Unit H, Santa Cruz, CA 95060",
    "notes": "Custom winemaking services, estate wines"
})

results["found_websites"].append({
    "name": "Neely Wine",
    "filename": "NEELY-WINE.md",
    "website": "https://www.neelywine.com/",
    "status": "✅",
    "address": "575 Portola Rd, Portola Valley, CA 94028",
    "notes": "Estate Pinot Noir & Chardonnay, Spring Ridge Vineyard"
})

results["found_websites"].append({
    "name": "Mancini di Lucca Winery",
    "filename": "MANCINI-DI-LUCCA-WINERY.md",
    "website": "https://www.mdlwines.com",
    "status": "✅",
    "address": "1480 E Main Ave, Morgan Hill, CA 95037",
    "notes": "Family-owned boutique winery, tastings in Napa"
})

results["not_found"].append({
    "name": "Discovino",
    "filename": "DISCOVINO.md",
    "status": "✅",
    "address": "6500 Brem Ln, Gilroy, CA 95020",
    "notes": "No website found in search results - may be very new or closed"
})

results["notes"].append({
    "name": "Wolff and Father Wines",
    "filename": "WOLFF-AND-FATHER-WINES.md",
    "status": "✅",
    "notes": "Limited online presence, confused with Wolff Vineyards in SLO. Appears to make cider and wine but no clear website."
})

# Save results
output_file = WIKI_DIR / "website_search_results.json"
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print(f"Results saved to {output_file}")
print(f"\nSummary:")
print(f"- Websites found: {len(results['found_websites'])}")
print(f"- Not found: {len(results['not_found'])}")
print(f"- Notes: {len(results['notes'])}")
