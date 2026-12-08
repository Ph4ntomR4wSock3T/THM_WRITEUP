# 🔍 R4wSock3T Discover

Un outil léger et rapide de découverte d'hôtes sur le réseau local via le protocole **ARP** (inspiré de `netdiscover`), développé en Python avec **Scapy** et **Rich**.
<br><br>


!['image'](apercu.png)
<br><br>


## ✨ Fonctionnalités

* **Détection automatique :** Récupère par défaut l'interface réseau active et calcule la plage réseau associée.
* **Scan actif + Écoute continue :** Envoie des requêtes ARP en arrière-plan tout en capturant les réponses en temps réel grâce au multithreading.
* **Identification des constructeurs :** Résout automatiquement le fabricant de chaque appareil via son adresse MAC (base OUI).
* **Affichage dynamique :** Tableau mis à jour en direct dans le terminal grâce à `rich`.
* **Export JSON sécurisé :** Sauvegarde propre des résultats en fin de scan (avec vérification préalable pour éviter d'écraser un fichier existant).

## 📦 Prérequis & Installation

Assurez-vous d'avoir **Python 3.3+** installé, puis installez les dépendances nécessaires :

```bash
pip install scapy rich
```

## 🚀 Utilisation

La manipulation de paquets bruts (*raw sockets*) nécessite des privilèges administrateur (`sudo` sous Linux/macOS ou Administrateur sous Windows).

### Commandes de base

```bash
# Lancer un scan avec les paramètres par défaut (interface active, masque /24)
sudo python3 discover.py

# Spécifier une interface réseau et un masque personnalisé
sudo python3 discover.py -i wlan0 -r 24

# Exporter les résultats dans un fichier JSON à l'arrêt du scan (Ctrl+C)
sudo python3 discover.py -o resultats.json
```

### Options disponibles

| Option | Description | Valeur par défaut |
| :--- | :--- | :--- |
| `-i` | Interface réseau à écouter | Interface active (`conf.iface`) |
| `-r` | Masque de sous-réseau (notation CIDR) | `24` |
| `-o` | Chemin du fichier de sortie `.json` | Aucune (affichage uniquement) |
| `-h` | Affiche l'aide et les options | - |

