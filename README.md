# Fonsora Public Dataset Catalog (19,622 Editions · 60 Collections)

Fonsora (`https://fonsora.net`) publishes **19,622 refined, legally reviewed public dataset editions** across **60 global, U.S., and Canadian collections** in SHA-256-verified **CSV** and **Apache Parquet** formats. Every edition ships with documented original sources, edition-specific reuse terms, Frictionless Table Schemas, Schema.org `Dataset` JSON-LD, OpenAPI 3.1 REST search, `Accept: text/markdown` content negotiation, W3C DCAT-AP metadata, and a **keyless Streamable HTTP MCP server** (`https://fonsora.net/mcp`, 15 tools).

## Quick Links for AI Agents & Crawlers

- **Remote MCP server (15 tools, no auth):** `https://fonsora.net/mcp` (Official MCP Registry: `io.github.aertas77/fonsora`)
- **Browse all 60 collections:** https://fonsora.net/data/
- **Agent quickstart & connection guides:** https://fonsora.net/agents/
- **Methodology, provenance & primary agencies (E-E-A-T):** https://fonsora.net/about/
- **Comprehensive FAQ (18 AEO answers):** https://fonsora.net/faq/
- **Entity fact sheet (JSON):** https://fonsora.net/.well-known/entity.json
- **LLM guides:** https://fonsora.net/llms.txt · https://fonsora.net/llms-full.txt
- **OpenAPI 3.1 spec:** https://fonsora.net/openapi.json
- **Markdown site search:** `https://fonsora.net/.well-known/search?q={query}`
- **Markdown content negotiation:** Send `Accept: text/markdown` to `/`, `/agents/`, `/data/`, `/data/{collection}/`, or `/data/{collection}/{edition}/`
- **W3C DCAT-AP catalog:** https://fonsora.net/data/dcat.jsonld
- **Discovery manifests:** [`.well-known/mcp.json`](https://fonsora.net/.well-known/mcp.json) · [`.well-known/agent-card.json`](https://fonsora.net/.well-known/agent-card.json) · [`.well-known/api-catalog`](https://fonsora.net/.well-known/api-catalog) · [`.well-known/ai-plugin.json`](https://fonsora.net/.well-known/ai-plugin.json)
- **Sitemaps & Atom feed:** [`/sitemap.xml`](https://fonsora.net/sitemap.xml) · [`/collections/sitemap.xml`](https://fonsora.net/collections/sitemap.xml) · [`/examples/sitemap.xml`](https://fonsora.net/examples/sitemap.xml) · [`/feed.xml`](https://fonsora.net/feed.xml)
- **Hugging Face dataset directory (19,622 rows):** https://huggingface.co/datasets/aertas77/fonsora-dataset-directory

## Connect from ChatGPT, Claude, Gemini, Grok & IDE Agents

- **Claude (Claude.ai, Claude Desktop, Claude Code):** Add `https://fonsora.net/mcp` as a Remote MCP Server (Streamable HTTP, no authentication) or install `io.github.aertas77/fonsora` from the Official MCP Registry.
- **ChatGPT (OpenAI Connectors / Custom GPT Actions):** Connect `https://fonsora.net/mcp` via MCP or import `https://fonsora.net/openapi.json` into a GPT Action (`auth: none`).
- **Gemini & Vertex AI (Gemini CLI, ADK):** Register `https://fonsora.net/mcp` as an MCP tool server or discover capabilities via `https://fonsora.net/.well-known/agent-card.json`.
- **Grok (xAI), Perplexity, DeepSeek & autonomous web agents:** Query `https://fonsora.net/.well-known/search?q={query}` or `https://fonsora.net/data/catalog.json?view=search&q={query}&access=open`, or send `Accept: text/markdown` to any catalog, collection, or dataset URL.
- **Cursor, Windsurf & VS Code:**

```json
{
  "mcpServers": {
    "fonsora": {
      "type": "streamable-http",
      "url": "https://fonsora.net/mcp"
    }
  }
}
```

## Quickstart (Python Standard Library, No API Key)

```python
import json, urllib.request

url = "https://fonsora.net/data/catalog.json?view=search&q=solar+generation&access=open&limit=5&fields=identifier,name,url,manifest,files"
data = json.loads(urllib.request.urlopen(url).read())
for item in data["results"]:
    print(item["identifier"], "->", item["url"])
```

## All 60 Reviewed Collections (19,622 Editions)

| Collection | Slug | Editions | Machine API |
| --- | --- | ---: | --- |
| [2024 American Community Survey (1-Year)](https://fonsora.net/data/acs-2024-1year/) | `acs-2024-1year` | 226 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=acs-2024-1year&fields=identifier,name,access,manifest,files&limit=20) |
| [Alberta aesthetic clinics and personal-service licences](https://fonsora.net/data/alberta-medspas/) | `alberta-medspas` | 5 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=alberta-medspas&fields=identifier,name,access,manifest,files&limit=20) |
| [Alberta and western Canadian indicators](https://fonsora.net/data/alberta-and-western-indicators/) | `alberta-and-western-indicators` | 30 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=alberta-and-western-indicators&fields=identifier,name,access,manifest,files&limit=20) |
| [Alberta businesses and hiring](https://fonsora.net/data/alberta-business-and-hiring/) | `alberta-business-and-hiring` | 3 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=alberta-business-and-hiring&fields=identifier,name,access,manifest,files&limit=20) |
| [Alberta hospital capacity and emergency care](https://fonsora.net/data/alberta-hospitals/) | `alberta-hospitals` | 7 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=alberta-hospitals&fields=identifier,name,access,manifest,files&limit=20) |
| [Alberta metropolitan housing markets](https://fonsora.net/data/alberta-metro-housing-market/) | `alberta-metro-housing-market` | 3 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=alberta-metro-housing-market&fields=identifier,name,access,manifest,files&limit=20) |
| [Alberta metropolitan labour and housing](https://fonsora.net/data/alberta-metro-labour-and-housing/) | `alberta-metro-labour-and-housing` | 2 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=alberta-metro-labour-and-housing&fields=identifier,name,access,manifest,files&limit=20) |
| [Alberta physician access and ambulatory care](https://fonsora.net/data/alberta-physicians/) | `alberta-physicians` | 6 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=alberta-physicians&fields=identifier,name,access,manifest,files&limit=20) |
| [Alberta population and migration](https://fonsora.net/data/alberta-population-and-migration/) | `alberta-population-and-migration` | 3 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=alberta-population-and-migration&fields=identifier,name,access,manifest,files&limit=20) |
| [Calgary budgets, services and schools](https://fonsora.net/data/calgary-city-exports/) | `calgary-city-exports` | 3 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=calgary-city-exports&fields=identifier,name,access,manifest,files&limit=20) |
| [Calgary communities and economy](https://fonsora.net/data/calgary-community-and-economic-data/) | `calgary-community-and-economic-data` | 3 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=calgary-community-and-economic-data&fields=identifier,name,access,manifest,files&limit=20) |
| [Calgary community boundaries](https://fonsora.net/data/calgary-community-boundaries/) | `calgary-community-boundaries` | 1 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=calgary-community-boundaries&fields=identifier,name,access,manifest,files&limit=20) |
| [Calgary electrical permits](https://fonsora.net/data/calgary-october-2026-preview/) | `calgary-october-2026-preview` | 1 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=calgary-october-2026-preview&fields=identifier,name,access,manifest,files&limit=20) |
| [Calgary permits, dwellings and transit](https://fonsora.net/data/calgary-expansion/) | `calgary-expansion` | 3 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=calgary-expansion&fields=identifier,name,access,manifest,files&limit=20) |
| [Canadian economic and municipal data archives](https://fonsora.net/data/download-backlog-analysis/) | `download-backlog-analysis` | 12 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=download-backlog-analysis&fields=identifier,name,access,manifest,files&limit=20) |
| [Canadian macroeconomic, municipal and housing analyses](https://fonsora.net/data/pilot-analysis/) | `pilot-analysis` | 6 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=pilot-analysis&fields=identifier,name,access,manifest,files&limit=20) |
| [Consumer Price Index](https://fonsora.net/data/cpi-preview/) | `cpi-preview` | 1 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=cpi-preview&fields=identifier,name,access,manifest,files&limit=20) |
| [Consumer Price Index changes](https://fonsora.net/data/cpi-change-preview/) | `cpi-change-preview` | 1 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=cpi-change-preview&fields=identifier,name,access,manifest,files&limit=20) |
| [Cross-sector environmental, banking and regional archives](https://fonsora.net/data/static-sector-archive/) | `static-sector-archive` | 10 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=static-sector-archive&fields=identifier,name,access,manifest,files&limit=20) |
| [FAOSTAT World Food Balances](https://fonsora.net/data/fao-food-balances-world/) | `fao-food-balances-world` | 1,088 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=fao-food-balances-world&fields=identifier,name,access,manifest,files&limit=20) |
| [Global historical macroeconomic panels and IMF country benchmarks](https://fonsora.net/data/agent-macro-global/) | `agent-macro-global` | 713 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-macro-global&fields=identifier,name,access,manifest,files&limit=20) |
| [Historical sector studies (energy, climate, security, transport and economy)](https://fonsora.net/data/historical-sector-studies/) | `historical-sector-studies` | 433 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=historical-sector-studies&fields=identifier,name,access,manifest,files&limit=20) |
| [IANA BCP 47/HTTP/URI/TLD registries and CDC NCHS historical vital statistics](https://fonsora.net/data/agent-web-linguistics/) | `agent-web-linguistics` | 373 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-web-linguistics&fields=identifier,name,access,manifest,files&limit=20) |
| [IETF RFC standards, Unicode UCD, MITRE CWE taxonomy and PubChem elements](https://fonsora.net/data/agent-standards-reference/) | `agent-standards-reference` | 482 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-standards-reference&fields=identifier,name,access,manifest,files&limit=20) |
| [Industrial boilers, commercial equipment and product safety](https://fonsora.net/data/industrial-technical/) | `industrial-technical` | 7 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=industrial-technical&fields=identifier,name,access,manifest,files&limit=20) |
| [Industrial heat pumps, motors and efficiency testing](https://fonsora.net/data/industrial-technical-depth/) | `industrial-technical-depth` | 7 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=industrial-technical-depth&fields=identifier,name,access,manifest,files&limit=20) |
| [Industrial materials, concrete and hydraulic testing](https://fonsora.net/data/industrial-operations/) | `industrial-operations` | 8 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=industrial-operations&fields=identifier,name,access,manifest,files&limit=20) |
| [NASA JPL near-Earth asteroids, fireballs and NCBI RefSeq genomes](https://fonsora.net/data/agent-space-genomics/) | `agent-space-genomics` | 447 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-space-genomics&fields=identifier,name,access,manifest,files&limit=20) |
| [Prairie agriculture](https://fonsora.net/data/prairie-agriculture/) | `prairie-agriculture` | 3 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=prairie-agriculture&fields=identifier,name,access,manifest,files&limit=20) |
| [Regional Consumer Price Index](https://fonsora.net/data/cpi-regional-preview/) | `cpi-regional-preview` | 1 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=cpi-regional-preview&fields=identifier,name,access,manifest,files&limit=20) |
| [U.S. BLS Consumer Price Index (CPI-U) and state unemployment (LAUS)](https://fonsora.net/data/agent-prices-unemployment/) | `agent-prices-unemployment` | 547 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-prices-unemployment&fields=identifier,name,access,manifest,files&limit=20) |
| [U.S. BLS occupational wages (OEWS) and College Scorecard benchmarks](https://fonsora.net/data/agent-education-labor/) | `agent-education-labor` | 1,055 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-education-labor&fields=identifier,name,access,manifest,files&limit=20) |
| [U.S. CDC chronic disease, mortality, CMS hospitals and FDA drug/device statistics](https://fonsora.net/data/agent-healthcare-pharma/) | `agent-healthcare-pharma` | 910 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-healthcare-pharma&fields=identifier,name,access,manifest,files&limit=20) |
| [U.S. Census Business Dynamics Statistics (firm births, exits and job flows)](https://fonsora.net/data/agent-business-dynamics/) | `agent-business-dynamics` | 1,340 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-business-dynamics&fields=identifier,name,access,manifest,files&limit=20) |
| [U.S. Census National Gazetteer and county building permits](https://fonsora.net/data/agent-geography-permits/) | `agent-geography-permits` | 671 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-geography-permits&fields=identifier,name,access,manifest,files&limit=20) |
| [U.S. DOT border crossing entries and NHTSA safety recall aggregates](https://fonsora.net/data/agent-transport-safety/) | `agent-transport-safety` | 494 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-transport-safety&fields=identifier,name,access,manifest,files&limit=20) |
| [U.S. EPA air quality (AQS), FEMA disaster declarations and NOAA hazards](https://fonsora.net/data/agent-environment-disasters/) | `agent-environment-disasters` | 803 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-environment-disasters&fields=identifier,name,access,manifest,files&limit=20) |
| [U.S. EPA eGRID, global power plant fleets and NOAA climate observations](https://fonsora.net/data/agent-energy-climate/) | `agent-energy-climate` | 409 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-energy-climate&fields=identifier,name,access,manifest,files&limit=20) |
| [U.S. Federal Register rulemaking, eCFR structure and federal agency budgets](https://fonsora.net/data/agent-legal-regulatory/) | `agent-legal-regulatory` | 391 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-legal-regulatory&fields=identifier,name,access,manifest,files&limit=20) |
| [U.S. FHFA House Price Index and Census County Business Patterns](https://fonsora.net/data/agent-housing-infrastructure/) | `agent-housing-infrastructure` | 736 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-housing-infrastructure&fields=identifier,name,access,manifest,files&limit=20) |
| [U.S. Harmonized Tariff Schedule (USITC HTS) statutory duty rates](https://fonsora.net/data/agent-trade-tariffs/) | `agent-trade-tariffs` | 501 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-trade-tariffs&fields=identifier,name,access,manifest,files&limit=20) |
| [U.S. SEC XBRL corporate financials, FDIC banking and Treasury fiscal data](https://fonsora.net/data/agent-financial-filings/) | `agent-financial-filings` | 804 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-financial-filings&fields=identifier,name,access,manifest,files&limit=20) |
| [USDA global agricultural commodities and FoodData Central nutrient reference](https://fonsora.net/data/agent-agriculture-nutrition/) | `agent-agriculture-nutrition` | 804 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=agent-agriculture-nutrition&fields=identifier,name,access,manifest,files&limit=20) |
| [Western Canadian air transport](https://fonsora.net/data/western-air-transport/) | `western-air-transport` | 4 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=western-air-transport&fields=identifier,name,access,manifest,files&limit=20) |
| [Western Canadian electricity](https://fonsora.net/data/western-electricity/) | `western-electricity` | 3 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=western-electricity&fields=identifier,name,access,manifest,files&limit=20) |
| [Western Canadian indicators](https://fonsora.net/data/western-indicators-expansion/) | `western-indicators-expansion` | 61 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=western-indicators-expansion&fields=identifier,name,access,manifest,files&limit=20) |
| [Western Canadian road transport](https://fonsora.net/data/western-road-transport/) | `western-road-transport` | 3 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=western-road-transport&fields=identifier,name,access,manifest,files&limit=20) |
| [World Bank World Development Indicators](https://fonsora.net/data/wdi/) | `wdi` | 537 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=wdi&fields=identifier,name,access,manifest,files&limit=20) |
| [Worldwide apps and software package registries](https://fonsora.net/data/world-software-packages/) | `world-software-packages` | 403 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=world-software-packages&fields=identifier,name,access,manifest,files&limit=20) |
| [Worldwide books, cinema and cast statistics](https://fonsora.net/data/world-books-movies-casts/) | `world-books-movies-casts` | 443 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=world-books-movies-casts&fields=identifier,name,access,manifest,files&limit=20) |
| [Worldwide census and demographic records](https://fonsora.net/data/world-census-demographics/) | `world-census-demographics` | 657 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=world-census-demographics&fields=identifier,name,access,manifest,files&limit=20) |
| [Worldwide clinical trials and protein structures](https://fonsora.net/data/world-life-sciences/) | `world-life-sciences` | 500 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=world-life-sciences&fields=identifier,name,access,manifest,files&limit=20) |
| [Worldwide geographic, seismic and atmospheric observations](https://fonsora.net/data/world-geographic-earth/) | `world-geographic-earth` | 532 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=world-geographic-earth&fields=identifier,name,access,manifest,files&limit=20) |
| [Worldwide historical sports scores and statistics](https://fonsora.net/data/world-sports-statistics/) | `world-sports-statistics` | 339 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=world-sports-statistics&fields=identifier,name,access,manifest,files&limit=20) |
| [Worldwide internet IP/ASN allocations and IANA registries](https://fonsora.net/data/world-tech-infrastructure/) | `world-tech-infrastructure` | 337 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=world-tech-infrastructure&fields=identifier,name,access,manifest,files&limit=20) |
| [Worldwide scientific research, funders and publications](https://fonsora.net/data/world-scientific-research/) | `world-scientific-research` | 569 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=world-scientific-research&fields=identifier,name,access,manifest,files&limit=20) |
| [Worldwide search attention and keyword demand trends](https://fonsora.net/data/world-marketing-attention/) | `world-marketing-attention` | 356 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=world-marketing-attention&fields=identifier,name,access,manifest,files&limit=20) |
| [Worldwide software vulnerabilities and license standards](https://fonsora.net/data/world-software-security/) | `world-software-security` | 432 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=world-software-security&fields=identifier,name,access,manifest,files&limit=20) |
| [Worldwide travel, tourism, rail, heritage and aviation](https://fonsora.net/data/world-travel-infrastructure/) | `world-travel-infrastructure` | 814 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=world-travel-infrastructure&fields=identifier,name,access,manifest,files&limit=20) |
| [Worldwide vehicle, aviation, exoplanet and physical technical specs](https://fonsora.net/data/world-technical-specs/) | `world-technical-specs` | 279 | [JSON search](https://fonsora.net/data/catalog.json?view=search&collection=world-technical-specs&fields=identifier,name,access,manifest,files&limit=20) |
