[English](README.md) | **Português (Brasil)**

# Dados públicos do Brasil e dos EUA: exemplos prontos

Exemplos mantidos pela OpenGov Data.

## 1. Licitações abertas do PNCP, grátis e sem chave

`licitacoes_abertas.py` lê a API pública do PNCP, filtra por palavra e grava um CSV que abre no Excel. Só precisa de Python 3.

```bash
python licitacoes_abertas.py --uf RN --palavras software,internet --dias 30 --paginas 10
```

Cuidados que o script já toma: filtra a palavra no seu computador, ignora acentos, tenta de novo quando a API falha e avisa quando sobraram páginas sem ler. As flags e a saída do script permanecem em português.

## 2. Cinco robôs prontos

A OpenGov Data cria e mantém estes robôs na Apify. **São produto nosso e cobram por resultado**; confira o preço e os limites atuais na página de cada um antes de executar.

| Dado | Robô | Entrada de exemplo | Amostra |
|---|---|---|---|
| Licitações, vencedores e preços (PNCP) | [brazil-pncp-tenders](https://apify.com/opengov-data/brazil-pncp-tenders) | [JSON](entradas/brazil-pncp-tenders.json) | [CSV](amostras/brazil-pncp-tenders.csv) |
| Empresas por CNAE e cidade (CNPJ) | [brazil-cnpj-leads](https://apify.com/opengov-data/brazil-cnpj-leads) | [JSON](entradas/brazil-cnpj-leads.json) | [CSV](amostras/brazil-cnpj-leads.csv) |
| Oportunidades de contratos federais dos EUA (SAM.gov) | [us-sam-gov-opportunities](https://apify.com/opengov-data/us-sam-gov-opportunities) | [JSON](entradas/us-sam-gov-opportunities.json) | [CSV](amostras/us-sam-gov-opportunities.csv) |
| Profissionais e organizações de saúde dos EUA (NPI Registry) | [us-npi-providers](https://apify.com/opengov-data/us-npi-providers) | [JSON](entradas/us-npi-providers.json) | [CSV](amostras/us-npi-providers.csv) |
| Vagas abertas nas páginas de carreira das empresas (Greenhouse, Lever e outros) | [ats-job-boards](https://apify.com/opengov-data/ats-job-boards) | [JSON](entradas/ats-job-boards.json) | [CSV](amostras/ats-job-boards.csv) |

`rodar_robo.py` executa qualquer um deles em Python, sem instalar pacotes. Precisa de conta e token da Apify.

```bash
export APIFY_TOKEN=...   # PowerShell: $env:APIFY_TOKEN="..."
python rodar_robo.py brazil-pncp-tenders --saida tenders.csv --teto 0.05
python rodar_robo.py us-sam-gov-opportunities --campos responseDeadline,title,samUrl --saida sam.csv
```

`--teto` limita quanto a execução pode cobrar, em dólares (padrão 0,05). `--campos` escolhe as colunas. Para mudar a busca, edite o arquivo em `entradas/`.

A mesma chamada com curl:

```bash
curl -X POST "https://api.apify.com/v2/acts/opengov-data~brazil-pncp-tenders/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"mode":"open","keywords":["software"],"states":["RN"],"maxResults":10}'
```

## Sobre as amostras

Até cinco linhas por robô, coletadas em 28/12/2026 de fontes públicas. São um retrato do dia: prazos vencem e vagas fecham. Nomes de contato, telefones e e-mails ficaram de fora. Se você coletar dados de contato, confira as regras de privacidade que valem para o seu caso (LGPD no Brasil).

Projeto independente, sem vínculo com governo, empresa ou registro citado. Se você só precisa de um estado de vez em quando, o script grátis basta.

## Licença

A [licença MIT](LICENSE) cobre só o código dos exemplos deste repositório. Os dados em `amostras/` vêm das fontes públicas citadas acima e seguem as regras delas. Os robôs na Apify são um produto separado e pago, e não estão incluídos.
