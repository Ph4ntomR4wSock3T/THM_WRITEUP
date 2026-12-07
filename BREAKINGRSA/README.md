# TRYHACKME : BREAKING RSA

!['proifl'](IMAGES/profil.png)

### I suggest using the pycryptodome Python library to answer the RSA-related questions below.

## How many services are running on the box?

```bash
rustscan -a $IP
```
!['images1'](IMAGES/2.png)
<br><br>

## What is the name of the hidden directory on the web server? (without leading '/')
<br><br>
On utilise gobuster avec (common wordlist) pour enumerer les pages 

!['image2'](IMAGES/3.png)
<br><br>


## What is the length of the discovered RSA key? (in bits)

!['image3'](IMAGES/4.png)

## What are the last 10 digits of n? (where 'n' is the modulus for the public-private key pair)

#### convertisson le cle rsa en format PEM et enregistrons la sortie dans un fichier 

```bash
ssh-keygen -f id_rsa.pub -e -m PEM | openssl rsa -pubin -text -noout > id_rsa_hex
```


!['image5'](IMAGES/5.png)
<br><br>


##### il est preferable de notoyer le fichier afin d'enlever tous les chaines qui ne font pas partie du cle

!['image6'](IMAGES/6.png)


## Factorize n into prime numbers p and q

No Answer needed
<br><br>


## What is the numerical difference between p and q?

ici on utilise l'algo de factorisation de fermat pour trouver p et q

!['image7'](IMAGES/7.png)

## Generate the private key using p and q (take e = 65537)

No answer needed
<br><br>

## What is the flag?

recovkey.py
```bash

#if faut d'abord installer la biblio pycryptodome
#on fait un import du code ferm.py pour utiliser directement la methode factorize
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

```
<br><br>

##### cle privee sauvegarder 
<br>


!['image8'](IMAGES/8.png)
<br><br>


##### ON DONNE LES PERMISSIONS NECESSAIRE ET ON SE CONNECTE AVEC 'ROOT'

!['image9'](IMAGES/9.png)