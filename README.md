# Fonsora Canadian data catalog

Find free Canadian datasets on labour, housing, electricity, agriculture, transportation, and municipal services. Fonsora publishes downloadable CSV and Parquet releases with coverage, source links, attribution and file checksums.

- [Browse the datasets](https://fonsora.net/data/)
- [Read the live catalog as JSON](https://fonsora.net/data/catalog.json)
- [Use the guide for data agents](https://fonsora.net/llms.txt)

## Find a dataset

To study monthly electricity generation in Alberta, British Columbia and Saskatchewan, use the catalog to find the reporting period, the original source, and the files available for analysis.

```sh
curl -fsS https://fonsora.net/data/catalog.json |
  jq '.dataset[] | select(.identifier == "western-electricity/electricity-generation") |
      {name, url, temporalCoverage, isBasedOn, creditText, license, distribution}'
```

The `distribution` array gives the content URL, format and SHA-256 checksum of each file. Get the current file URL from the catalog when you download. Each release identifies its licence and attribution. Some CMHC releases require an agreement before download.

To explore those figures in a browser, [compare wind and solar’s share of monthly generation](https://fonsora.net/examples/western-electricity/). The example reads Fonsora’s electricity CSV and cites the underlying Statistics Canada table.

## Run a comparison

The Calgary example reads the latest month available in the permits dataset and compares the number of permits issued with the same month a year earlier. The Python script uses the standard library and prints the City of Calgary source alongside the result.

- [Walkthrough and source links](https://fonsora.net/examples/calgary-building-permits/)
- [View or download the Python script on GitHub Gist](https://gist.github.com/aertas77/575ded3701982a34249aea32bbc761ac)

For questions or corrections, email [admin@fonsora.net](mailto:admin@fonsora.net).
