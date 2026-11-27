
import sys

magasin_actuel = None
total = 0.0

for line in sys.stdin:
    line = line.strip()
    magasin, montant = line.split("\t")

    montant = float(montant)

    if magasin == magasin_actuel:
        total += montant
    else:
        if magasin_actuel is not None:
            print("{}\t{:.2f}".format(magasin_actuel, total))

        magasin_actuel = magasin
        total = montant

if magasin_actuel is not None:
    print("{}\t{:.2f}".format(magasin_actuel, total))
