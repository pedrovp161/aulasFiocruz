import sys

sequencia = sys.argv[1] if len(sys.argv) > 1 else "ATGCGCTAGCTA"
gc = (sequencia.count("G") + sequencia.count("C")) / len(sequencia) * 100
print(f"Sequência: {sequencia} | Tamanho: {len(sequencia)} pb | GC: {gc:.2f}%")


# python teste_bioinfo.py
# python teste_bioinfo.py GGCGCGCGCATATAT