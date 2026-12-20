# TRYHACKME : MAYHEM
<br>

!['image'](IMAGES/profil.png)
<br><br>

- MD5 HASH : ***a7d64354e4b8798cff6e063449c1e64f***


## Answer the questions below

- LANCER WIRESHARK ET OUVRER LE FICHIER TRAFFIC.PCAPNG

Lorsque vous faites un clic droit sur un paquet HTTP suspect -> Follow -> HTTP Stream, observez le corps (payload) de la requete.
Le trafic passe sur du HTTP classique (port 80) et non du HTTPS (TLS). Wireshark affiche donc les en-tetes HTTP en clair, mais le corps de la requete reste lisible cela prouve que l'application elle-meme chiffre ses donnees avant de les envoyer.

QUAND ON EXTRAIT LE FICHIER NOTEPAD.EXE
- FILE > EXPORT OBJECT > HTTP > NOTEPAD.EXE
```bash
strings notepad.exe
)+c6
c|w{
9JLX
~=d]
demon.x64.exe
 # la on sait qu'il ne s'agit pas du vrai notepad.exe
```

si on inspecte le traffic HTTP on y voit le mot **deadbeef**

deadbeef est un mot de passe technique (ou « signature ») placé au tout début des messages du virus pour que le serveur du pirate reconnaisse immédiatement que c'est bien son programme qui lui parle.

POUR QUE LE SERVEUR ET LE VIRUS PUISSENT SE COMPRENDRE IL DOIVENT TOUS LES DEUX DISPOSER DU CLE AES ET DU VECTEUR D'INITIALISATION (IV)
<br>

Vous pouvez filtrer avec
```text
tcp.port == 80 && http.method.request == "POST"
```

#### LA STRUCTURE DU PREMIER  PACKET (POST) (ECHANGE DE CLE AES):
- **TAILLE** : 4 OCTETS
- **MAGIC BYTES** : 4 OCTETS (`deadbeef`)
- **AGENT ID** : 4 OCTETS
- **DEMON ID** : 4 OCTETS
- **COMMANDE ID** : 4 OCTETS
- **CLE AES** : 32 OCTETS
- **IV NONCE** : 16 OCTETS
- **PAYLOAD** : tous ce qui reste (chiffre)

#### STRUCTURE DU RESTE DES PACKET (POST) (COMMUNICATION):
- **MAGIC BYTES** : 4 OCTETS (`deadbeef`)
- **AGENT ID** : 4 OCTETS
- **COMMANDE ID** : 4 OCTETS
- **REQUEST ID** : 4 OCTETS
- **PAYLOAD** : tous ce qui reste

- VOUS POUVEZ FAIRE UN TOUR POUR ESSAYER DE COMPRENDRE ['HAVOC FRAMEWORK DEFENSIVE'](https://www.immersivelabs.com/resources/c7-blog/havoc-c2-framework-a-defensive-operators-guide)

- OUTIL POUR DECHIFFRER LE TRAFFIC  :  ['CYBERCHEF'](https://gchq.github.io/CyberChef/)

INSPECTONS D'ABORD LE PREMIER PACKET APPLIQUEZ LE FILTRE :
- FAITE UN CLIQUE DROIT SUR LE PACKET > COPY > COPY AS HEX STREAM
```text
0800270f20780800271dca5a08004500013fc02e4000800600000a0002260a000225e003005033964057b39a416650182014197c000000000113deadbeef0e9fb7d80000006300000000946cf2f65ac2d2b868328a18dedcc296cc40fa28fab41a0c34dcc010984410ca8cd00c3e349290565aaa5a8c3aacd430340cd2bc567802a30e1c2722bb2135dbfe9b76cc0f486e975aaf1f21a6ad13f9ef282131470a0191c974b4f5c2369005227811dcfb9708192e358fe9dfbf4214760291da15237a0f2e5db5b1e718d48ef01af5e724767c95a1b5c136cc744d75edcb1747847d1b6a22df5a23531442b73329c2b2ae46e1ab2506f548bd1b706892c6d4b8c66c206b0a668752ef7203b3e7627cb2fa5677998779347a00d75cadc5e60d67f78e4cbe1318e8d738475d774ae18dbb6ee25e0a3c3255dfe2b0fc3e220e87fd3a5c7bba8ed1df272387b57fd836f0
```
Pour info un caractere est code sur 1 octet en ASCII en hexadecimal 1 octet s'ecrit toujours sur 2 caracteres.
<br><br>
!['images'](IMAGES/1.png)
<br><br>

#####  LA ON APPLIQUE JUSTE LA STRUCTURE 
- `ON REPERE LE MAGIC BYTES` **DEADBEEF** : **deadbeef**
- **AGENT ID** : **0e9fb7d8** `juste apres le magic bytes`
- **DEMON ID** : **00000063**
- **COMMANDE ID** : **00000000**
- **CLE AES** : **946cf2f65ac2d2b868328a18dedcc296cc40fa28fab41a0c34dcc010984410ca**
- **IV NONCE** : **8cd00c3e349290565aaa5a8c3aacd430**
- **PAYLOAD** : **340...36f0**  `tout ce qui suite`

#### LES AUTRES PACKETS 
`ON REFAIT LE MEME ETAPE REPERER LE MAGIC BYTES ENSUITE 4 + 4 + 4 = 12 octets donc 24 caractere hexadecimal a saute`
##### LES PAYLOADS COMMENCE LA PLUPART PAR UN SIGNATURE : 3E93
<REMARQUE POUR LE USERNAME : PASSWORD si on regarde quand on ouvre la connexion au Packet  376 le prochain packet ne contient pas de donnees
donc faudra supprime le filtre et inspecter de 276 a 381 qui affiche commande succesfuly>
<br><br>

!['images'](IMAGES/2.png)
<br><br>

**ON SUPPRIME TOUT CA ET ON GARDE JUSTE DE 3E93 A LA FIN**
<br>

ON PEUT OUVRIR CYBERCHEF : RECHERCHE AES DECRYPT
- KEY : CLE AES
- IV : IV NONCE
- MODE : CTR
- INPUT : `toujours le payload`

RETORUNONS SUR WIRESHARK LES PACKETS DE TAILLE < 100 NE SONT PAS VRM INTERESSANT
```text
tcp.port == 80 && http.method.request == "POST"
```
<br><br>


TOUJOURS CLIQUE DROIT > COPY > COPY AS HEX STREAM ON DECOUPE ET ON COLLE LE PAYLOAD DANS LE CHAMP INPUT

```text
PACKET No : < 239 >

UserName		SID
====================== ====================================
CLIENTSERVER\paco	S-1-5-21-679395392-3966376528-1349639417-1103


PACKET No : < 274 >

Windows IP Configuration

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . : home
   Link-local IPv6 Address . . . . . : fe80::e134:1b0c:c8d5:3020%6
   IPv4 Address. . . . . . . . . . . : 10.0.2.38
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : 10.0.2.1

PACKET No : < 341 >

THM{HavOc_C2_DeCRypTing_is_Fun_Fun_FUN}

PACKET No : < 378 >

C:\Windows\System32\cmd.exe : ner user administrator WfD3hz3AXZ4n /add

PACKET No : < 580 >


Volume in drive C has no label.
Volume Serial Number is D284-F445

 Directory of C:\Users\paco\Desktop\Files

11/14/2023  08:14 PM    <DIR>          .
11/14/2023  08:14 PM    <DIR>          ..
11/14/2023  08:14 PM               555 clients.csv
               1 File(s)            555 bytes
               2 Dir(s)  94,010,060,800 bytes free



PACKET No : < 610 > 

+username,password,email
jchristophle0,gH5#g..mL,acox0@clientserver.thm
arother1,fT4&tf>i'c%4%,efishenden1@clientserver.thm
mstitcher2,mB8#jDp*O$Tv}?,ograal2@clientserver.thm
smcbayne3,cV3&uD9w.,rdeeble3@clientserver.thm
afearby4,zO8.dugy9dq,mhartridge4@clientserver.thm
jrowley5,"mE8#uZV48nU&Mc,5",wcumes5@clientserver.thm
fbillitteri6,"kX7`\@4#+{a5,",asnalham6@clientserver.thm
jpowers7,kK2/ix%2i8U6L$A,awarrack7@clientserver.thm
cpattinson8,wX4\ZmomV78GBRa+,kstickels8@clientserver.thm
wrait9,THM{I_Can_SEE_ThE_fiL3_YoU_ToOk},fgoodall9@clientserver.thm
```

```text
What is the SID of the user that the attacker is executing everything under? : S-1-5-21-679395392-3966376528-1349639417-1103
What is the Link-local IPv6 Address of the server? Enter the answer exactly as you see it. : fe80::e134:1b0c:c8d5:3020%6
The attacker printed a flag for us to see. What is that flag? : THM{HavOc_C2_DeCRypTing_is_Fun_Fun_FUN}
The attacker added a new account as a persistence mechanism. What is the username and password of that account? Format is username:password  : administrato:WfD3hz3AXZ4n
The attacker found an important file on the server. What is the full path of that file? : C:\Users\paco\Desktop\Files\clients.csv
What is the flag found inside the file from question 5? : THM{I_Can_SEE_ThE_fiL3_YoU_ToOk}
```