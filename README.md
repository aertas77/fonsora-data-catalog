# Find and cite public datasets with Fonsora

Which housing datasets cover the years you want to study? Search Fonsora for a topic, pick two editions, and compare their dates, sources and row counts before downloading. [Try a housing search](https://fonsora.net/data/?explore=1&q=housing)

Working in a notebook or building a data agent? The same search is free to run without an API key. Follow a result to its source, download conditions and file checksums, or export a citation in BibTeX, RIS or CSL JSON. [Try the JSON search](https://fonsora.net/data/catalog.json?view=search&q=housing&limit=5&fields=identifier%2Cname%2Crows) · [API help](https://fonsora.net/data/catalog.json?view=help)

- [Browse all currently available datasets](https://fonsora.net/data/)
- [Read the live catalog as JSON](https://fonsora.net/data/catalog.json)
- [Use the guide for data agents](https://fonsora.net/llms.txt)

## Find data for an agent

On December 2, 2026, the live catalog listed 630 dataset editions in 28 collections. Of those, 621 offered direct downloads and nine required an agreement. Search the live catalog for current availability. [Collection finder for Excel or Google Sheets](agent-guide/collection-finder.csv)

1. Search for a topic and add `access=open` when you need a direct download. Each result gives the edition identifier, dates and landing page. [Try a housing search](https://fonsora.net/data/catalog.json?view=search&q=housing&access=open&limit=3)
2. Use the edition identifier to request its manifest. Read the terms, select a format, download the file and compare its SHA-256 with the value in the manifest. [Electricity edition manifest](https://fonsora.net/data/catalog.json?view=manifest&id=western-electricity%2Felectricity-generation)
3. Cite the original source alongside the Fonsora edition. [Electricity edition citation](https://fonsora.net/data/catalog.json?view=cite&id=western-electricity%2Felectricity-generation&format=bibtex)

## Explore every collection

Browse the November 30, 2026 directory of 412 dataset editions across 28 collections. Each entry links to its Fonsora page for source notes, current availability and download terms. The notebook searches the live catalog and can verify a selected CSV or Parquet file. [Browse the full directory](directory/README.md) · [Download the directory as JSON Lines](directory/editions.jsonl) · [Open the notebook in Colab](https://colab.research.google.com/github/aertas77/fonsora-data-catalog/blob/main/explore-fonsora.ipynb)

## Canadian data examples

The electricity walkthrough compares annual 2007 net generation in Alberta, British Columbia and Saskatchewan. This query checks the current catalog for the edition and returns its source, reporting period and download links when available.

```sh
curl -fsS https://fonsora.net/data/catalog.json |
  jq '.dataset[] | select(.identifier == "western-electricity/electricity-generation") |
      {name, url, temporalCoverage, isBasedOn, creditText, license, distribution}'
```

The `distribution` array gives the content URL, format and SHA-256 checksum of each file. Get the current file URL from the catalog when you download. Each release identifies its licence and attribution. Check the edition page for any agreement required before download.

The notebook checks the CSV checksum, calculates each province’s share of the three-province total, and prints the original Statistics Canada source. [Read the notebook](western-electricity-2007.ipynb) · [Run in Colab](https://colab.research.google.com/github/aertas77/fonsora-data-catalog/blob/main/western-electricity-2007.ipynb) · [Walkthrough](https://fonsora.net/examples/western-electricity/)

The Canadian air pollutant emissions notebook compares six national estimates in 2017 and 2023 using each pollutant’s 1990 baseline. It checks the six reviewed CSVs before calculating the changes in percentage points. [Read the notebook](canada-air-pollutants.ipynb) · [Run in Colab](https://colab.research.google.com/github/aertas77/fonsora-data-catalog/blob/main/canada-air-pollutants.ipynb) · [Walkthrough and edition links](https://fonsora.net/examples/canada-air-pollutants/)

## Run a comparison

The Calgary walkthrough shows how to compare the number of building permits issued in one month with the same month a year earlier. Its Python example uses the standard library and identifies the City of Calgary as the source.

- [Walkthrough and source links](https://fonsora.net/examples/calgary-building-permits/)
- [View or download the Python script on GitHub Gist](https://gist.github.com/aertas77/575ded3701982a34249aea32bbc761ac)

For questions or corrections, email [admin@fonsora.net](mailto:admin@fonsora.net).
