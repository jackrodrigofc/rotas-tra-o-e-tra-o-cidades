"""Altera apenas o título da janela inicial do OpenTTD 15.3, preservando as licenças."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("openttd")
files = (
    root / "src/lang/english.txt",
    root / "src/lang/brazilian_portuguese.txt",
)
for filename in files:
    if not filename.is_file():
        raise SystemExit(f"Arquivo de idioma nao encontrado: {filename}")
    original = filename.read_text(encoding="utf-8-sig")
    pattern = re.compile(r"(?m)^(\\s*STR_INTRO_CAPTION\\s*:\\s*(?:\\{WHITE\\})?)([^\\r\\n]*)$")
    if len(pattern.findall(original)) != 1:
        raise SystemExit(f"Nao encontrei exatamente uma chave STR_INTRO_CAPTION em {filename}")
    edited = pattern.sub(lambda match: match.group(1) + "Rotas & Cidades", original, count=1)
    filename.write_text(edited, encoding="utf-8", newline="")
    print(f"Alterado: {filename}")
print("Personalizacao inicial concluida.")
