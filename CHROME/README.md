# TRYHACKME : CHROME
<br>

!['profile'](profile.png)
<br><br>

### 1. Extraction de la cle de chiffrement et du vecteur d'initialisation

on extrait les chaines de caracteres unicode dans l'executable avec strings 

```bash
--strings -e l transfer.exe

[REDACTED]
[REDACTED]
C:\Users\hadri\Downloads\files.zip
C:\Users\hadri\Downloads\encrypted_files
File encrypted and saved successfully.
Error: 
VS_VERSION_INFO
VarFileInfo
Translation
StringFileInfo
000004b0
Comments
CompanyName
FileDescription
transfer
FileVersion
1.0.0.0
InternalName
transfer.exe
LegalCopyright
Copyright 
  2023
LegalTrademarks
OriginalFilename
transfer.exe
ProductName
transfer
ProductVersion
1.0.0.0
Assembly Version
1.0.0.0

```
On recup la cle AES : [REDACTED] et le Vecteur d'initialisation : [REDACTED]

On convertir les deux en hexadecimal pour pouvoir les utiliser avec openssl afin de dechiffer l'archive et extraire son contenu dans le rep decrypted_files .
<br><br>

### 2. Dechiffrement de l'archive

```bash
┌──(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME]
└─$ KEY_HEX=$(printf "[REDACTED]" | xxd -p -c 64)
IV_HEX=$(printf "[REDACTED]" | xxd -p -c 32)

┌──(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME]
└─$ openssl enc -d -aes-256-cbc -in encrypted_files -out files.zip -K "$KEY_HEX" -iv "$IV_HEX"

┌──(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME]
└─$ unzip files.zip -d decrypted_files
Archive:  files.zip
   creating: decrypted_files/AppData/
   creating: decrypted_files/AppData/Roaming/
   creating: decrypted_files/AppData/Roaming/Adobe/
   creating: decrypted_files/AppData/Roaming/Adobe/Flash Player/
   creating: decrypted_files/AppData/Roaming/Adobe/Flash Player/NativeCache/
   creating: decrypted_files/AppData/Roaming/Microsoft/
   creating: decrypted_files/AppData/Roaming/Microsoft/Protect/
   ........
```
<br><br>

### 3. Analyse da la base de donnees 'Login Data'

Chrome stocke les identifiant enregistres dans une base de donnees SQLite appelee 'Login Data', on peut examiner sa structure et extraire des infos comme les url,nom_user ou mot de passe chiffres.

```bash
cd "decrypted_files/AppData/Local/Google/Chrome/User Data/Default"

┌──(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME/decrypted_files/AppData/Local/Google/Chrome/User Data/Default]
└─$ sqlite3 'Login Data' '.tables'
field_info              meta                    sync_entities_metadata
insecure_credentials    password_notes          sync_model_metadata   
logins                  stats                 

┌──(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME/decrypted_files/AppData/Local/Google/Chrome/User Data/Default]
└─$ sqlite3 'Login Data' '.schema logins'
CREATE TABLE logins (origin_url VARCHAR NOT NULL, action_url VARCHAR, username_element VARCHAR, username_value VARCHAR, password_element VARCHAR, password_value BLOB, submit_element VARCHAR, signon_realm VARCHAR NOT NULL, date_created INTEGER NOT NULL, blacklisted_by_user INTEGER NOT NULL, scheme INTEGER NOT NULL, password_type INTEGER, times_used INTEGER, form_data BLOB, display_name VARCHAR, icon_url VARCHAR, federation_url VARCHAR, skip_zero_click INTEGER, generation_upload_status INTEGER, possible_username_pairs BLOB, id INTEGER PRIMARY KEY AUTOINCREMENT, date_last_used INTEGER NOT NULL DEFAULT 0, moving_blocked_for BLOB, date_password_modified INTEGER NOT NULL DEFAULT 0, UNIQUE (origin_url, username_element, username_value, password_element, signon_realm));
CREATE INDEX logins_signon ON logins (signon_realm);

┌──(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME/decrypted_files/AppData/Local/Google/Chrome/User Data/Default]
└─$ sqlite3 'Login Data' 'Select origin_url,username_value,password_value from logins'
Bi>��P8z���a������9s;�▒m/|Administrator|v10侙   �s4��zveRg�
https://worksite.thm/|chrome|v10�jl����Kv��-!&����1�(��
                                                       uv-y7��>�}h�~

┌──(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME/decrypted_files/AppData/Local/Google/Chrome/User Data/Default]
└─$ sqlite3 'Login Data' 'Select origin_url,username_value,hex(password_value) from logins'
https://mysecuresite.thm/|Administrator|[REDACTED]
https://worksite.thm/|chrome|[REDACTED]
```
ici on a l'utilisateur Adminstrator et chrome avec leur mot de passe chiffre.
<br><br>

### 4. Localisation du master key DPAPI

Windows utilise DPAPI(Data Protection api) pour proteger certaine donnees sensible, notament des cles cryptographiques,donc il nous suffit de localiser le dossier Protect et identifier le Masterkey correspondant au SID du user .
```bash
┌──(venv)(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME]
└─$ find . -type d -name Protect
./decrypted_files/AppData/Roaming/Microsoft/Protect

┌──(venv)(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME]
└─$ find ./decrypted_files/AppData/Roaming/Microsoft/Protect -type f -print
./decrypted_files/AppData/Roaming/Microsoft/Protect/[REDACTED-SID]/[REDACTED-MASTER KEY]
./decrypted_files/AppData/Roaming/Microsoft/Protect/CREDHIST
```
<br><br>

### 5. Extraction et cassage du hash DPAPI
 puis DPAPImk2john pour generer un hash exploitable par John.

```bash

┌──(venv)(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME]
└─$ python3 /usr/share/john/DPAPImk2john.py -S "S-1-5-21-3854677062-280096443-3674533662-1001" -mk "decrypted_files/AppData/Roaming/Microsoft/Protect/[REDACTED-SID]/[REDACTED-MASTER KEY]" -c local > hash.txt

┌──(venv)(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME]
└─$ john hash.txt
Using default input encoding: UTF-8
Loaded 1 password hash (DPAPImk, DPAPI masterkey file v1 and v2 [SHA1/MD4 PBKDF2-(SHA1/SHA512)-DPAPI-variant 3DES/AES256 256/256 AVX2 8x])
No password hashes left to crack (see FAQ)

┌──(venv)(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME]
└─$ john --show hash.txt
?:[REDACTED PASSWORD]

1 password hash cracked, 0 left
```
On a reussi a le cracker avec john ,maintenant on doit installer les dependances necessaire aux operations cryptographiques et a l'utilisation d'impacket pour pouvoir dechiffrer la Master key avec un script disponible sur 
['dpapi script'](https://github.com/fortra/impacket/blob/master/examples/dpapi.py)
<br><br>

### 6. Installation des dependances necessaires

```bash
python3 -m venv venv
source venv/bin/activate

python3 -m pip install six pycryptodome pycryptodomex impacket
```
<br><br>

### 7. Dechiffrement du master key dpapi

```bash

┌──(venv)(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME]
└─$ python3 dpapi.py masterkey -file "decrypted_files/AppData/Roaming/Microsoft/Protect/[REDACTED-SID]/[REDACTED-MASTER KEY]" -sid "[REDACTED-SID]" -password [REDACTED PASSWORD]
Impacket v0.13.1 - Copyright Fortra, LLC and its affiliated companies 

[MASTERKEYFILE]
Version     :        2 (2)
Guid        : [REDACTED]
Flags       :        5 (5)
Policy      :        0 (0)
MasterKeyLen: 000000b0 (176)
BackupKeyLen: 00000090 (144)
CredHistLen : 00000014 (20)
DomainKeyLen: 00000000 (0)

Decrypted key with User Key (SHA1)
Decrypted key: [REDACTED]
```
<br><br>

### 8. Extracttion du blob depuis 'Local State'

chrome enregistre sa cle de chiffrement protegee dans le fichier 'Local State' au format JSON on decode sa valeur en base64 et on retire les cinq premiers octets correspondant a l'en tete dpapi pour obtenir le blob a dechiffrer.

```bash

┌──(venv)(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME]
└─$ python3 -c '
import json, base64

path = "decrypted_files/AppData/Local/Google/Chrome/User Data/Local State"

with open(path) as f:
    data = json.load(f)

blob = base64.b64decode(data["os_crypt"]["encrypted_key"])[5:]

with open("chrome_dpapi.blob", "wb") as f:
    f.write(blob)

print(f"Blob extracted: {len(blob)} bytes")
'
Blob extracted: 262 bytes

```
<br><br>

### 9. Recuperation de la cle AES de chrome
On utilise le master key avec dpapi.py unprotect pour deproteger le blob de chrome

```bash


┌──(venv)(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME]
└─$ python3 dpapi.py unprotect -file chrome_dpapi.blob -key [REDACTED] -outfile chrome_key.bin
Impacket v0.13.1 - Copyright Fortra, LLC and its affiliated companies 

Successfully decrypted data

┌──(venv)(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME]
└─$ xxd chrome_key.bin
[REDACTED]

┌──(venv)(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME]
└─$ wc -c chrome_key.bin
32 chrome_key.bin

```
<br><br>

### 10. Dechiffrement
On transmet la cle AES ad dcp.py pour dechiffrer les valeurs contenues dans la base 'Login Data',ainsi on obtient les URL,les nom d'utilisateurs et les mot de passe .
['dcp script'](https://github.com/palmenas/dcp/blob/main/dcp.py)

```bash
┌──(venv)(jokerzinho㉿kali)-[~/Desktop/TRYHACKME/CHROME]
└─$ python3 dcp.py \
-S "[REDACTED]" \
-P "decrypted_files/AppData/Local/Google/Chrome/User Data/Default/Login Data"
Sequence: 0
URL: [REDACTED]
User Name: Administrator
Password: [REDACTED]

**************************************************
Sequence: 1
URL: [REDACTED]
User Name: chrome
Password: [REDACTED]

**************************************************


```

John 😂
