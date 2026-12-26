**English** | [Português (Brasil)](README.pt-BR.md)

# Public data from Brazil and the US: ready-to-use examples

Examples maintained by OpenGov Data.

## 1. Open tenders from PNCP, free and without an API key

`licitacoes_abertas.py` reads Brazil's public PNCP API, filters by keyword and saves an Excel-compatible CSV. Only Python 3 is required.

```bash
python licitacoes_abertas.py --uf RN --palavras software,internet --dias 30 --paginas 10
```

The script filters keywords locally, ignores accents, retries failed API requests and warns when pages remain unread. Its command-line flags and output remain in Portuguese.

## 2. No local installation

OpenGov Data maintains Actors on Apify. Check each Actor's pricing and limits before running it; the Python script above queries PNCP directly without an account or API key.

| Data | Actor |
|---|---|
| Brazilian tenders, winners and prices (PNCP) | [brazil-pncp-tenders](https://apify.com/opengov-data/brazil-pncp-tenders) |
| Brazilian companies by CNAE and city (CNPJ) | [brazil-cnpj-leads](https://apify.com/opengov-data/brazil-cnpj-leads) |
| US federal contracts (SAM.gov) | [us-sam-gov-opportunities](https://apify.com/opengov-data/us-sam-gov-opportunities) |

```bash
curl -X POST "https://api.apify.com/v2/acts/opengov-data~brazil-pncp-tenders/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"mode":"open","keywords":["software"],"states":["RN"],"maxResults":10}'
```

Independent project, not affiliated with any government. If you only need occasional queries for one Brazilian state, the free script is enough.
