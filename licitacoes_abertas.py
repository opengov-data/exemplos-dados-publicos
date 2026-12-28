"""Licitações abertas do PNCP filtradas por palavra, em CSV. Só Python 3, sem chave.

python licitacoes_abertas.py --uf RN --palavras software,internet --dias 30 --paginas 5
"""
import argparse, csv, datetime as dt, json, sys, time, unicodedata, urllib.error, urllib.parse, urllib.request
from email.utils import parsedate_to_datetime

API = "https://pncp.gov.br/api/consulta/v1/contratacoes/proposta"


def sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower()) if not unicodedata.combining(c))


def combina(objeto, palavras):
    texto = sem_acento(objeto)
    return not palavras or any(sem_acento(p) in texto for p in palavras)


def espera(erro, tentativa):
    """Segundos até tentar de novo: Retry-After, se vier; senão 5, 10, 20, 40 no erro 429 e 1, 2, 4, 8 nos outros."""
    pedido = ((getattr(erro, "headers", None) or {}).get("Retry-After") or "").strip()
    if pedido.isdigit():
        return int(pedido)
    try:
        return max(0, (parsedate_to_datetime(pedido) - dt.datetime.now(dt.timezone.utc)).total_seconds())
    except (TypeError, ValueError):
        return (5 if getattr(erro, "code", 0) == 429 else 1) * 2 ** tentativa


def pagina(params, tentativas=5, limite=120):
    for t in range(tentativas):
        try:
            with urllib.request.urlopen(f"{API}?{urllib.parse.urlencode(params)}", timeout=30) as r:
                corpo = r.read()
                return json.loads(corpo) if corpo else {"data": [], "totalPaginas": 0}  # 204 = nada encontrado
        except (urllib.error.URLError, TimeoutError) as erro:
            codigo = getattr(erro, "code", None)
            if codigo and codigo < 500 and codigo != 429:
                raise
            s = espera(erro, t)
            if t == tentativas - 1 or pagina.esperado + s > limite:
                motivo = "limitou as consultas (erro 429)" if codigo == 429 else f"não respondeu ({erro})"
                sys.exit(f"O PNCP {motivo}. Nenhum arquivo foi gravado. Aguarde {max(60, round(s))} segundos ou mais e rode de novo.")
            print(f"PNCP pediu pausa ou falhou; nova tentativa em {s:.0f} s.", file=sys.stderr)
            time.sleep(s)
            pagina.esperado += s


pagina.esperado = 0  # segundos de pausa somados em toda a execução


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--uf", required=True)
    a.add_argument("--palavras", default="")
    a.add_argument("--dias", type=int, default=30, help="propostas que encerram nos próximos N dias")
    a.add_argument("--paginas", type=int, default=5, help="máximo de páginas de 50")
    a.add_argument("--saida", default="licitacoes.csv")
    o = a.parse_args()
    palavras = [p.strip() for p in o.palavras.split(",") if p.strip()]
    fim = (dt.date.today() + dt.timedelta(days=o.dias)).strftime("%Y%m%d")
    achadas, lidas, total = {}, 0, 0
    for n in range(1, o.paginas + 1):
        r = pagina({"dataFinal": fim, "uf": o.uf.upper(), "pagina": n, "tamanhoPagina": 50})
        total = r.get("totalPaginas") or 0
        for x in r["data"]:
            lidas += 1
            if combina(x.get("objetoCompra") or "", palavras):
                achadas[x["numeroControlePNCP"]] = x
        if n >= total:
            break
    with open(o.saida, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["encerra", "cidade", "orgao", "modalidade", "valor_estimado", "objeto", "numero_pncp"])
        for x in sorted(achadas.values(), key=lambda x: x.get("dataEncerramentoProposta") or ""):
            w.writerow([x.get("dataEncerramentoProposta"), x["unidadeOrgao"]["municipioNome"], x["orgaoEntidade"]["razaoSocial"],
                        x.get("modalidadeNome"), x.get("valorTotalEstimado"), x.get("objetoCompra"), x["numeroControlePNCP"]])
    print(f"{len(achadas)} de {lidas} licitações lidas -> {o.saida}")
    if total > o.paginas:
        print(f"Atenção: há {total} páginas e só {o.paginas} foram lidas; aumente --paginas.", file=sys.stderr)


assert combina("Locação de VEÍCULOS", ["veiculo"]) and not combina("merenda", ["software"])
if __name__ == "__main__":
    main()
