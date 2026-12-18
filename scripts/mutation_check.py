#!/usr/bin/env python3
"""mutation_check.py — nascimento 17/12/2026: mutacao dirigida real.
Mutantes nomeados em copias temporarias; a suite alvo mata cada um.
thresholds break = 100 (nenhum mutante vivo). Repo nao e tocado."""

import os
import shutil
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THRESHOLDS = {"break": 100}
COPIAR = ["src", "tests", "data", "docs", "scripts", "pyproject.toml"]
TEST_CMD = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"] + [
    "tests/test_elevacao.py",
    "tests/test_finance.py",
]
MUTANTES = [
    [
        "src/divida_que_pesa/finance.py",
        "juros_mes = round(renda * percentual / 100, 2)",
        "juros_mes = round(renda * percentual / 1000, 2)",
        "juros sobre renda dez vezes menor",
    ],
    [
        "src/divida_que_pesa/finance.py",
        '"juros_12_meses": round(juros_mes * 12, 2),',
        '"juros_12_meses": round(juros_mes * 11, 2),',
        "juros anuais com 11 meses",
    ],
    [
        "src/divida_que_pesa/finance.py",
        "economia_mes = round(juros_atual_mes - juros_novo_mes, 2)",
        "economia_mes = round(juros_novo_mes - juros_atual_mes, 2)",
        "economia da troca com sinal trocado",
    ],
    [
        "src/divida_que_pesa/finance.py",
        "if isinstance(valor, bool) or not isinstance(valor, (int, float)):",
        "if not isinstance(valor, (int, float)):",
        "bool aceito como numero",
    ],
]


def main():
    vivos = []
    for arquivo, original, mutado, descricao in MUTANTES:
        with tempfile.TemporaryDirectory() as tmp:
            for nome in COPIAR:
                origem = os.path.join(RAIZ, nome)
                if os.path.isdir(origem):
                    shutil.copytree(
                        origem,
                        os.path.join(tmp, nome),
                        ignore=shutil.ignore_patterns("__pycache__", "node_modules"),
                    )
                elif os.path.exists(origem):
                    shutil.copy(origem, os.path.join(tmp, nome))
            alvo = os.path.join(tmp, arquivo)
            fonte = open(alvo, encoding="utf-8").read()
            if original not in fonte:
                print(f"ERRO: trecho nao encontrado em {arquivo}: {original!r}")
                return 2
            open(alvo, "w", encoding="utf-8").write(fonte.replace(original, mutado, 1))
            env = dict(os.environ, PYTHONPATH=os.path.join(tmp, "src"))
            proc = subprocess.run(
                TEST_CMD,  # noqa: S603 - comando fixo da suite, sem shell
                cwd=tmp,
                capture_output=True,
                text=True,
                timeout=600,
                env=env,
            )
            morto = proc.returncode != 0
            print(f"{'MORTO' if morto else 'VIVO '} — {descricao}")
            if not morto:
                vivos.append(descricao)
    score = round((len(MUTANTES) - len(vivos)) / len(MUTANTES) * 100)
    print(f"mutation score {score}% (break {THRESHOLDS['break']}%)")
    if score < THRESHOLDS["break"]:
        print(f"FALHA: {len(vivos)} mutante(s) vivo(s).")
        return 1
    print(f"OK: {len(MUTANTES)}/{len(MUTANTES)} mutantes mortos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
