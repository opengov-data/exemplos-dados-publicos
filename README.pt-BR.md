[English](README.md) | **Português (Brasil)**

# Dados públicos do Brasil e dos EUA: exemplos prontos

Exemplos mantidos pela OpenGov Data.

## 1. Licitações abertas do PNCP, grátis e sem chave

`licitacoes_abertas.py` lê a API pública do PNCP, filtra por palavra e grava um CSV que abre no Excel. Só precisa de Python 3.

```bash
python licitacoes_abertas.py --uf RN --palavras software,internet --dias 30 --paginas 10
```

Cuidados que o script já toma: filtra a palavra no seu computador, ignora acentos, tenta de novo quando a API falha e avisa quando sobraram páginas sem ler. As flags e a saída do script permanecem em português.

## 2. Sem instalar nada

A OpenGov Data mantém robôs na Apify. Consulte os preços e limites de cada robô antes de executar; o script Python acima consulta o PNCP diretamente, sem conta ou chave.

| Dado | Robô |
|---|---|
| Licitações, vencedores e preços (PNCP) | [brazil-pncp-tenders](https://apify.com/opengov-data/brazil-pncp-tenders) |
| Empresas por CNAE e cidade (CNPJ) | [brazil-cnpj-leads](https://apify.com/opengov-data/brazil-cnpj-leads) |
| Contratos federais dos EUA (SAM.gov) | [us-sam-gov-opportunities](https://apify.com/opengov-data/us-sam-gov-opportunities) |

```bash
curl -X POST "https://api.apify.com/v2/acts/opengov-data~brazil-pncp-tenders/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"mode":"open","keywords":["software"],"states":["RN"],"maxResults":10}'
```

Projeto independente, sem vínculo com o governo. Se você só precisa de um estado de vez em quando, o script grátis basta.
