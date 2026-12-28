**English** | [Português (Brasil)](README.pt-BR.md)

# Public data from Brazil and the US: ready-to-use examples

Examples maintained by OpenGov Data.

## 1. Open tenders from PNCP, free and without an API key

`licitacoes_abertas.py` reads Brazil's public PNCP API, filters by keyword and saves an Excel-compatible CSV. Only Python 3 is required.

```bash
python licitacoes_abertas.py --uf RN --palavras software,internet --dias 30 --paginas 10
```

The script filters keywords locally, ignores accents, retries failed API requests and warns when pages remain unread. Its command-line flags and output remain in Portuguese.

## 2. Five ready-made robots (Actors)

OpenGov Data builds and maintains these Actors on Apify. **They are our own product and are charged per result**; check the current price and limits on each page before running.

| Data | Actor | Example input | Sample |
|---|---|---|---|
| Brazilian tenders, winners and prices (PNCP) | [brazil-pncp-tenders](https://apify.com/opengov-data/brazil-pncp-tenders) | [JSON](entradas/brazil-pncp-tenders.json) | [CSV](amostras/brazil-pncp-tenders.csv) |
| Brazilian companies by CNAE and city (CNPJ) | [brazil-cnpj-leads](https://apify.com/opengov-data/brazil-cnpj-leads) | [JSON](entradas/brazil-cnpj-leads.json) | [CSV](amostras/brazil-cnpj-leads.csv) |
| US federal contract opportunities (SAM.gov) | [us-sam-gov-opportunities](https://apify.com/opengov-data/us-sam-gov-opportunities) | [JSON](entradas/us-sam-gov-opportunities.json) | [CSV](amostras/us-sam-gov-opportunities.csv) |
| US healthcare providers and organizations (NPI Registry) | [us-npi-providers](https://apify.com/opengov-data/us-npi-providers) | [JSON](entradas/us-npi-providers.json) | [CSV](amostras/us-npi-providers.csv) |
| Open jobs from company career pages (Greenhouse, Lever and others) | [ats-job-boards](https://apify.com/opengov-data/ats-job-boards) | [JSON](entradas/ats-job-boards.json) | [CSV](amostras/ats-job-boards.csv) |

`rodar_robo.py` runs any of them from Python, with no packages to install. You need an Apify account and token.

```bash
export APIFY_TOKEN=...   # PowerShell: $env:APIFY_TOKEN="..."
python rodar_robo.py brazil-pncp-tenders --saida tenders.csv --teto 0.05
python rodar_robo.py us-sam-gov-opportunities --campos responseDeadline,title,samUrl --saida sam.csv
```

`--teto` caps what the run may charge, in US dollars (default 0.05). `--campos` picks the columns. To change the search, edit the file in `entradas/`.

The same call with curl:

```bash
curl -X POST "https://api.apify.com/v2/acts/opengov-data~brazil-pncp-tenders/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"mode":"open","keywords":["software"],"states":["RN"],"maxResults":10}'
```

## About the samples

Up to five rows per robot, collected on December 28, 2026, from public sources. They are a snapshot: deadlines pass and jobs close. Contact names, phones and e-mails were left out. If you collect contact data yourself, check the privacy rules that apply to you (LGPD in Brazil).

Independent project, not affiliated with any government, company or registry shown. If you only need occasional queries for one Brazilian state, the free script is enough.

## License

The [MIT license](LICENSE) covers only the example code in this repository. The data in `amostras/` comes from the public sources named above and stays under their own terms. The Actors on Apify are a separate, paid product and are not covered.
