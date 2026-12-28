"""Run an OpenGov Data Actor on Apify and save a CSV. Python 3 only.
Roda um robô da OpenGov Data na Apify e salva um CSV. Só Python 3.

export APIFY_TOKEN=...
python rodar_robo.py brazil-pncp-tenders --saida tenders.csv --teto 0.05
"""
import argparse, json, os, pathlib, sys, urllib.error, urllib.parse, urllib.request

a = argparse.ArgumentParser()
a.add_argument("robo", help="Actor name, same as the file in entradas/")
a.add_argument("--entrada", help="input JSON (default: entradas/<robo>.json)")
a.add_argument("--campos", default="", help="comma-separated columns (default: all)")
a.add_argument("--saida", default="saida.csv", help="output CSV")
a.add_argument("--teto", type=float, default=0.05, help="maximum charge for this run, in US$")
o = a.parse_args()
if not os.environ.get("APIFY_TOKEN"):
    sys.exit("Set APIFY_TOKEN first / Defina APIFY_TOKEN antes")

entrada = pathlib.Path(o.entrada or pathlib.Path(__file__).parent / "entradas" / f"{o.robo}.json").read_text(encoding="utf-8")
json.loads(entrada)  # stops here if the JSON is broken
parametros = {"format": "csv", "bom": "true", "maxTotalChargeUsd": o.teto}
if o.campos:
    parametros["fields"] = o.campos
pedido = urllib.request.Request(
    f"https://api.apify.com/v2/acts/opengov-data~{urllib.parse.quote(o.robo)}/run-sync-get-dataset-items?{urllib.parse.urlencode(parametros)}",
    data=entrada.encode(),
    headers={"Authorization": f"Bearer {os.environ['APIFY_TOKEN']}", "Content-Type": "application/json"},
)
try:
    with urllib.request.urlopen(pedido, timeout=320) as r:  # Apify ends the synchronous wait after 300 s
        pathlib.Path(o.saida).write_bytes(r.read())
except urllib.error.HTTPError as erro:
    sys.exit(f"HTTP {erro.code}: {erro.read().decode(errors='replace')[:500]}")
print(o.saida)
