"""Monta os pacotes ZIP das skills para instalação em agentes de IA.

O Copilot recebe a skill como um arquivo ZIP com SKILL.md e as pastas de
apoio na raiz. O pacote exclui o que serve só à manutenção (testes e
avaliações) e o que o Copilot não aceita (cache de Python). Antes de gravar,
confere os limites publicados pela Microsoft para agentes no Agent Builder:

  - até 350 arquivos por pacote, 25 MB por arquivo e 50 MB no total;
  - profundidade máxima de três níveis de diretório;
  - instruções do SKILL.md com menos de 20 mil caracteres;
  - somente os tipos de arquivo da lista oficial.

Arquivo fora da lista não entra no pacote e é reportado como erro.

Uso:
    python scripts/empacotar.py --skill NOME [--saida dist]
    python scripts/empacotar.py --todos
    python scripts/empacotar.py --baixar

--baixar regrava os pacotes prontos publicados em baixar/, em dois formatos:
com a pasta da skill dentro do ZIP (Claude, ChatGPT, Antigravity) e com o
SKILL.md na raiz (Gemini e Copilot).
"""
import argparse
import json
import zipfile
from pathlib import Path

EXTENSOES_ACEITAS = {
    ".json", ".xml", ".yaml", ".yml", ".ini", ".config", ".utf8", ".docx", ".doc", ".docm", ".pdf",
    ".txt", ".rtf", ".md", ".ppt", ".pptx", ".ppsm", ".xlsx", ".xls", ".xlsm", ".csv", ".tsv",
    ".html", ".htm", ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".log",
    ".py", ".js", ".mjs", ".cjs", ".ts", ".mts", ".sh", ".bash",
}
PASTAS = ("references", "assets", "scripts")
EXCLUIR_PARTES = ("__pycache__", "tests", "evals")
LIMITE_ARQUIVOS = 350
LIMITE_ARQUIVO_MB = 25
LIMITE_PACOTE_MB = 50
LIMITE_PROFUNDIDADE = 3
LIMITE_SKILL_CARACTERES = 20_000
AVISOS = {}


def arquivos_da_skill(pasta):
    """SKILL.md e o conteúdo de references/, assets/ e scripts/, sem cache."""
    arquivos = [pasta / "SKILL.md"]
    for nome in PASTAS:
        base = pasta / nome
        if base.is_dir():
            arquivos += [p for p in sorted(base.rglob("*"))
                         if p.is_file() and not set(p.relative_to(pasta).parts) & set(EXCLUIR_PARTES)
                         and p.suffix != ".pyc"]
    return arquivos


def conferir(pasta):
    """Devolve (erros, arquivos). Erros impedem o pacote de ser gravado."""
    erros = []
    caminho = pasta / "SKILL.md"
    if not caminho.is_file():
        return ["SKILL.md ausente"], []
    texto = caminho.read_bytes().decode("utf-8", errors="replace")
    if len(texto) >= LIMITE_SKILL_CARACTERES:
        # Limite do Copilot. Não impede o pacote, que serve também a outras plataformas.
        AVISOS.setdefault(pasta.name, set()).add(
            f"SKILL.md com {len(texto)} caracteres, acima do limite de {LIMITE_SKILL_CARACTERES} do Copilot")
    arquivos = arquivos_da_skill(pasta)
    if len(arquivos) > LIMITE_ARQUIVOS:
        erros.append(f"{len(arquivos)} arquivos (limite {LIMITE_ARQUIVOS})")
    total = 0
    for arquivo in arquivos:
        rel = arquivo.relative_to(pasta)
        if arquivo.suffix.lower() not in EXTENSOES_ACEITAS:
            erros.append(f"tipo de arquivo não aceito: {rel.as_posix()}")
        if len(rel.parts) > LIMITE_PROFUNDIDADE:
            erros.append(f"profundidade acima de {LIMITE_PROFUNDIDADE}: {rel.as_posix()}")
        tamanho = arquivo.stat().st_size
        total += tamanho
        if tamanho > LIMITE_ARQUIVO_MB * 1_000_000:
            erros.append(f"arquivo acima de {LIMITE_ARQUIVO_MB} MB: {rel.as_posix()}")
    if total > LIMITE_PACOTE_MB * 1_000_000:
        erros.append(f"total acima de {LIMITE_PACOTE_MB} MB")
    return erros, arquivos


FORMATOS_PARA_BAIXAR = (
    ("claude-chatgpt-antigravity", True, ""),
    ("gemini-copilot", False, "-gemini-copilot"),
)


EXTENSOES_TEXTO = {
    ".md", ".txt", ".csv", ".tsv", ".json", ".xml", ".yaml", ".yml", ".ini", ".config", ".utf8",
    ".html", ".htm", ".log", ".py", ".js", ".mjs", ".cjs", ".ts", ".mts", ".sh", ".bash", ".cff", "",
}


def conteudo(arquivo):
    """Texto com fim de linha LF, como no repositório; binários intactos."""
    dados = arquivo.read_bytes()
    if arquivo.suffix.lower() in EXTENSOES_TEXTO:
        return dados.replace(b"\r\n", b"\n")
    return dados


def empacotar(pasta, saida, com_pasta=False, sufixo=""):
    erros, arquivos = conferir(pasta)
    destino = Path(saida) / f"{pasta.name}{sufixo}.zip"
    prefixo = f"{pasta.name}/" if com_pasta else ""
    if erros:
        return {"skill": pasta.name, "ok": False, "erros": erros, "zip": None}
    destino.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for arquivo in arquivos:
            z.writestr(prefixo + arquivo.relative_to(pasta).as_posix(), conteudo(arquivo),
                       compress_type=zipfile.ZIP_DEFLATED)
        licenca = pasta.parents[1] / "LICENSE"
        if licenca.is_file():
            z.writestr(prefixo + "LICENSE.txt", conteudo(licenca), compress_type=zipfile.ZIP_DEFLATED)
    return {"skill": pasta.name, "ok": True, "erros": [], "avisos": sorted(AVISOS.get(pasta.name, ())), "zip": str(destino),
            "arquivos": len(arquivos), "bytes": destino.stat().st_size}


def principal():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--skill", action="append", help="nome de uma skill (repetível)")
    parser.add_argument("--todos", action="store_true")
    parser.add_argument("--baixar", action="store_true", help="regrava os pacotes prontos em baixar/")
    parser.add_argument("--saida", default="dist")
    parser.add_argument("--raiz", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args()
    raiz = Path(args.raiz).resolve()
    nomes = args.skill or ([p.name for p in sorted((raiz / "skills").iterdir()) if p.is_dir()] if args.todos or args.baixar else [])
    if not nomes:
        parser.error("informe --skill NOME ou --todos")
    resultados = []
    for nome in nomes:
        pasta = raiz / "skills" / nome
        if not pasta.is_dir():
            resultados.append({"skill": nome, "ok": False, "erros": ["pasta da skill ausente"], "zip": None})
            continue
        destino = Path(args.saida) if Path(args.saida).is_absolute() else raiz / args.saida
        if args.baixar:
            resultados += [empacotar(pasta, raiz / "baixar" / formato, com_pasta, sufixo)
                           for formato, com_pasta, sufixo in FORMATOS_PARA_BAIXAR]
        else:
            resultados.append(empacotar(pasta, destino))
    print(json.dumps(resultados, ensure_ascii=False, indent=2))
    raise SystemExit(0 if all(r["ok"] for r in resultados) else 1)


if __name__ == "__main__":
    principal()
