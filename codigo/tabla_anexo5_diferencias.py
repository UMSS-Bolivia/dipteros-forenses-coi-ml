"""Tabla del Anexo 9.5-2: diferencia de exactitud balanceada entre cada modelo y BLAST
por estrato de identidad, con IC de 95 % y valores p. Ejecutar desde la raiz del repositorio."""
import pandas as pd

ENTRADA = "resultados_objetivo4/estratos_identidad_diferencias.csv"
SALIDA = "resultados_objetivo4/anexo5_diferencias_estratos.tsv"

ESTRATOS = [("<90", "<90 %"), ("90-95", "90–95 %"), ("95-98", "95–98 %"),
            ("98-99", "98–99 %"), (">=99", "≥99 %")]
MODELOS = [("SVM DNABERT-2", "SVM · DNABERT-2"), ("SVM k=4", "SVM · k = 4"),
           ("SVM NT50M", "SVM · NT50M"), ("RF k=4", "RF · k = 4"),
           ("SVM k=3", "SVM · k = 3"), ("RF k=3", "RF · k = 3")]
ESCENARIOS = [("completo", "a) Escenario completo"), ("sin_G00001", "b) Escenario sin G00001")]


def num(x):
    return f"{x:.4f}".replace("-", "−").replace(".", ",")


def pval(p):
    return "≤ 0,001" if p <= 0.001 else f"{p:.4f}".replace(".", ",")


d = pd.read_csv(ENTRADA)
d = d[d["metrica"] == "exactitud_balanceada"]
texto = []
for esc, titulo in ESCENARIOS:
    texto.append(titulo)
    texto.append("\t".join(["Estrato", "Modelo", "Diferencia con BLAST", "IC 95 %", "p remuestreo", "p Holm"]))
    for est, est_txt in ESTRATOS:
        for mod, mod_txt in MODELOS:
            f = d[(d["escenario"] == esc) & (d["estrato"] == est) & (d["metodo"] == mod)]
            assert len(f) == 1, (esc, est, mod, len(f))
            r = f.iloc[0]
            texto.append("\t".join([est_txt, mod_txt, num(r["dif_vs_BLAST"]),
                                    f"{num(r['ic_inf'])} a {num(r['ic_sup'])}",
                                    pval(r["p_remuestreo"]), f"{r['p_holm']:.4f}".replace(".", ",")]))
    texto.append("")
open(SALIDA, "w", encoding="utf-8").write("\n".join(texto))
print("\n".join(texto))
print("Guardada:", SALIDA)
