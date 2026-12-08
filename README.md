# Fonsora Worldwide Public Data Catalog (8,142 Editions)

Fonsora publishes **8,142 refined, legally reviewed public datasets** in CSV and Parquet with full source attribution, exact-edition SHA-256 provenance, Schema.org `Dataset` JSON-LD metadata, REST search API, and an unauthenticated Streamable HTTP MCP server for AI and data agents.

- **Browse catalog:** https://fonsora.net/data/
- **Machine-readable catalog:** https://fonsora.net/data/catalog.json
- **Sitemap (8,145 URLs):** https://fonsora.net/sitemap.xml
- **Agent guide & MCP (`https://fonsora.net/mcp`):** https://fonsora.net/agents/ · https://fonsora.net/llms.txt
- **OpenAPI specification:** https://fonsora.net/openapi.json
- **Hugging Face dataset directory (8,142 rows):** https://huggingface.co/datasets/aertas77/fonsora-dataset-directory

## Worldwide Domains Covered

| Domain | Collection | Source Highlights |
| --- | --- | --- |
| Census & Demographics | `world-census-demographics`, `acs-2024-1year` | UN World Population Prospects 2024, U.S. Census Bureau Vintage 2024 & ACS |
| Travel, Rail, Heritage & Aviation | `world-travel-infrastructure` | OurAirports (PD), UNESCO World Heritage factual register, World Bank Tourism/Rail, Wikidata CC0 (hotels, campsites, parks, rail stations) |
| Geographic & Earth Observation | `world-geographic-earth` | NASA EP/TOMS v8 daily global ozone, USGS ComCat M4.5+ earthquakes, Natural Earth 1:110m |
| Scientific Research | `world-scientific-research` | OpenAlex CC0 1.0 (countries, funders, institutions, journals, topics) |
| Life Sciences | `world-life-sciences` | NIH/NLM ClinicalTrials.gov v2 aggregates, wwPDB/PDBe protein archive (CC0) |
| Apps & Software Packages | `world-software-packages` | Homebrew CLI & app casks install velocity, CRAN R Registry, F-Droid open-source Android metadata |
| Marketing & Search Attention | `world-marketing-attention` | Wikimedia Pageviews CC0 1.0 worldwide language demand & 2016–2025 keyword trends |
| Sports Statistics | `world-sports-statistics` | International Football Results 1872–2025 (CC0), Formula 1 historical constructor standings |
| Books, Movies & Casts | `world-books-movies-casts` | Project Gutenberg Public Domain catalog, Wikidata CC0 cinema & cast-credit statistics |
| Software Security & Licenses | `world-software-security` | U.S. CISA KEV, OSV.dev 15 ecosystems vulnerability counts, SPDX License List (CC0) |
| Technology & Internet Services | `world-tech-infrastructure` | All 5 Regional Internet Registries (ARIN/RIPE/APNIC/LACNIC/AFRINIC) IPv4/IPv6/ASN + IANA ports & MIME |
| Technical Specifications | `world-technical-specs` | U.S. EPA Fuel Economy 1984–2026, NASA Exoplanet Archive, NIST CODATA constants, OurAirports runway specs |
| Global Agriculture & Indicators | `fao-food-balances-world`, `wdi`, `historical-sector-studies`, Canadian & Alberta series | FAOSTAT World Food Balances, World Bank WDI, Statistics Canada, EIA, Alberta/Calgary open datasets |

## Quickstart for Data Agents

```python
import json, urllib.request
data = json.loads(urllib.request.urlopen("https://fonsora.net/data/catalog.json?view=search&q=clinical&limit=5").read())
for item in data["results"]:
    print(item["identifier"], item["url"])
```
