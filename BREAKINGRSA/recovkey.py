#if faut d'abord installer la biblio pycryptodome
#on fait un import du code ferm.py pour utiliser direct la methode factorize
from Crypto.PublicKey import RSA
import ferm

with open("id_rsa_hex","r") as f:
        data = f.read()
nvdata = data.replace(":","").replace("\n","").replace(" ","")

n = int(nvdata,16)

p,q = ferm.factorize(n)

# Calcul de d
e = 65537
phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)

key = RSA.construct((n, e, d, p, q))
with open("id_rsa", "wb") as f:
    f.write(key.export_key("PEM"))

print("cle prive sauvegarde dans id_rsa")
