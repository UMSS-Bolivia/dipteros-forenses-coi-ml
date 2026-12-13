"""Tabla del Anexo 9.5-4: las 20 comparaciones exploratorias entre los siete metodos
(diferencia de F1 macro A - B, IC de 95 % y valores p). Ejecutar desde la raiz del repositorio."""
import pandas as pd

ENTRADA = "resultados_objetivo4/comparaciones_pareadas.csv"
SALIDA = "resultados_objetivo4/anexo5_pares_exploratorios.tsv"
ESCENARIOS = [("completo", "a) Escenario completo"), ("sin_G00001", "b) Escenario sin G00001")]


def metodo(n):
    if n.startswith(("SVM ", "RF ")):
        pref, resto = n.split(" ", 1)
        return f"{pref} · {resto.replace('k=', 'k = ')}"
    return n


def num(x):
    return f"{x:.4f}".replace("-", "−").replace(".", ",")


def p4(p):
    return f"{p:.4f}".replace(".", ",")


def p_rem(p):
    return "≤ 0,001" if p <= 0.001 else p4(p)


d = pd.read_csv(ENTRADA)
print("filas por escenario y tipo:")
print(d.groupby(["escenario", "tipo"]).size().to_string())
texto = []
for esc, titulo in ESCENARIOS:
    e = d[(d["escenario"] == esc) & (d["tipo"] == "exploratoria")]
    print(f"{esc}: {len(e)} comparaciones exploratorias; "
          f"significativas con Holm (remuestreo): {(e['p_remuestreo_holm'] < 0.05).sum()}; "
          f"(Wilcoxon): {(e['p_wilcoxon_holm'] < 0.05).sum()}")
    texto.append(titulo)
    texto.append("\t".join(["Comparación (A − B)", "Diferencia de F1 macro", "IC 95 %", "p remuestreo",
                            "p Holm (remuestreo)", "p Wilcoxon", "p Holm (Wilcoxon)"]))
    for _, r in e.iterrows():
        texto.append("\t".join([f"{metodo(r['A'])} − {metodo(r['B'])}", num(r["dif_f1_macro"]),
                                f"{num(r['ic_inf'])} a {num(r['ic_sup'])}", p_rem(r["p_remuestreo"]),
                                p4(r["p_remuestreo_holm"]), p4(r["p_wilcoxon"]), p4(r["p_wilcoxon_holm"])]))
    texto.append("")
open(SALIDA, "w", encoding="utf-8").write("\n".join(texto))
print()
print("\n".join(texto))
print("Guardada:", SALIDA)
