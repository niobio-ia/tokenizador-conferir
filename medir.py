"""Mede quantos pedaços (tokens) cada tokenizador gasta por palavra, nos mesmos textos de teste do Nióbio.

Measures how many pieces (tokens) each tokenizer uses per word, on the same test texts Nióbio used.
Mide cuántas piezas (tokens) gasta cada tokenizador por palabra, con los mismos textos de prueba de Nióbio.

Uso / Usage / Uso:
    pip install -r requirements.txt
    python medir.py                      # Llama 3.2, Qwen 2.5 e Tucano
    python medir.py tri-64k.json         # também um arquivo local, com a impressão digital conferida

Os textos de teste são públicos: os primeiros 20 MB de cada arquivo abaixo, na ordem em que aparecem.
"""
import hashlib
import json
import re
import sys

import pyarrow.parquet as pq
from huggingface_hub import HfFileSystem, hf_hub_download
from tokenizers import Tokenizer

MB = 1024 * 1024
TESTE_MB = 20
TESTES = {
    "pt": "datasets/HuggingFaceFW/fineweb-2/data/por_Latn/test/000_00000.parquet",
    "es": "datasets/HuggingFaceFW/fineweb-2/data/spa_Latn/test/000_00000.parquet",
    "en": "datasets/HuggingFaceFW/fineweb-edu/sample/10BT/013_00000.parquet",
}
REFERENCIAS = {
    # unsloth/Llama-3.2-1B tem o mesmo tokenizer.json da Meta, sem precisar aceitar a licença
    "Llama 3.2": ("unsloth/Llama-3.2-1B", "6b9e4e7fb171f92fd137b777cc2714bf87d11576700a1dcd7a399e7bbe39537b"),
    "Qwen 2.5": ("Qwen/Qwen2.5-0.5B", "c0382117ea329cdf097041132f6d735924b697924d6f6fc3945713e96ce87539"),
    "Tucano": ("TucanoBR/Tucano-1b1", "5385b63a23d24d09e6b8ddb2d3d48329a358b3b82ff3cb74917db111ad4c1ea0"),
}
# Impressões digitais (SHA-256) dos arquivos do Nióbio medidos em 21/12/2026
NIOBIO = {
    "ae99ccbb5653170b4cc124349cea684e59fc8db25b46b591af0f9af6eab9e469": "Nióbio, 64 mil pedaços",
    "a0a47118775ce16ba83b48bb10137033ffb8d767d9e1f2678dc97b1d94c16a50": "Nióbio, 49 mil pedaços",
    "996de460558a5538ba2e6d7f19edc9bc179d6e1cdfacf2b82abba973701e0f16": "Nióbio, só português",
}
TERMOS = {
    "pt": ["faturamento", "prontuário", "glosa", "internação", "beneficiário", "operadora", "autorização", "anticoagulante",
           "hipertensão", "contraindicação", "jurisprudência", "inadimplência", "procuração", "rescisão", "cláusula",
           "contribuinte", "escrituração", "depreciação", "conciliação", "lançamento", "agrotóxico", "pulverização",
           "fertilizante", "irrigação", "manutenção", "ordem de serviço", "vulnerabilidade", "notificação",
           "não", "também", "você", "informações", "atendimento", "responsabilidade"],
}
PALAVRA = re.compile(r"\w+")


def sha256(caminho):
    return hashlib.sha256(open(caminho, "rb").read()).hexdigest()


def textos(caminho):
    """Lê o arquivo aos poucos e para quando passa de 20 MB, como na nossa medição."""
    fs = HfFileSystem()
    guardados, total = [], 0
    with fs.open(caminho, "rb", block_size=8 * MB) as f:
        for lote in pq.ParquetFile(f).iter_batches(batch_size=2000, columns=["text"]):
            for t in lote.column(0).to_pylist():
                if not t:
                    continue
                guardados.append(t)
                total += len(t.encode("utf-8"))
                if total >= TESTE_MB * MB:
                    return guardados
    return guardados


def medir(tk, testes, palavras):
    if hasattr(tk, 'no_padding'):
        tk.no_padding()
        tk.no_truncation()
    r = {k: sum(len(e.ids) for e in tk.encode_batch(v, add_special_tokens=False)) / palavras[k] for k, v in testes.items()}
    n = lambda s: len(tk.encode(s, add_special_tokens=False).ids)
    # O termo vai depois de "a ", para todos começarem com espaço do mesmo jeito
    r["termos"] = sum(n("a " + t) - n("a") for t in TERMOS["pt"]) / len(TERMOS["pt"])
    return r


def main():
    tks = {}
    for nome, (repo, esperado) in REFERENCIAS.items():
        p = hf_hub_download(repo, "tokenizer.json")
        print(f"{nome}: {repo} sha256 {'confere' if sha256(p) == esperado else 'DIFERENTE: ' + sha256(p)}")
        tks[nome] = Tokenizer.from_file(p)
    for p in sys.argv[1:]:
        h = sha256(p)
        nome = NIOBIO.get(h)
        print(f"{p}: sha256 {h} -> {nome or 'não é um dos arquivos publicados'}")
        tks[nome or p] = Tokenizer.from_file(p)

    print("Baixando os textos de teste (cerca de 60 MB)...", flush=True)
    testes = {k: textos(c) for k, c in TESTES.items()}
    palavras = {k: sum(len(PALAVRA.findall(t)) for t in v) for k, v in testes.items()}
    for k in testes:
        print(f"  {k}: {len(testes[k])} textos, {palavras[k]} palavras")

    res = {nome: medir(tk, testes, palavras) for nome, tk in tks.items()}
    print("\nPedaços por palavra, menor é melhor / Pieces per word, lower is better\n")
    print("| Tokenizador | PT | ES | EN | Termos PT |\n|---|---|---|---|---|")
    for nome, r in res.items():
        print(f"| {nome} | {r['pt']:.2f} | {r['es']:.2f} | {r['en']:.2f} | {r['termos']:.2f} |")
    json.dump(res, open("resultado.json", "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
