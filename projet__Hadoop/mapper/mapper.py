
import sys

for line in sys.stdin:
    fields = line.rstrip("\n").split("\t")

    if len(fields) == 6:
        magasin = fields[2]
        montant = fields[4]

        print("{}\t{}".format(magasin, montant))
