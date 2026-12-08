# SCANNER DE PORT

**R4wSockeT** (`scan_machine.py`) est un scanner de ports TCP rapide écrit en Python. Il utilise le multithreading pour analyser efficacement une cible, identifier les services associés aux ports ouverts et récupérer leurs bannières (*Banner Grabbing*).

## Fonctionnalités

* **Scan rapide multithreadé :** Utilise 100 threads simultanés avec gestion de file d'attente (`Queue`).
* **Modes de scan flexibles :** Scan d'un port unique, d'une plage personnalisée ou de la totalité des 65 535 ports.
* **Identification des services :** Résolution automatique du nom du service (`http`, `ssh`, `mysql`, etc.).
* **Banner Grabbing filtré :** Récupération et nettoyage des bannières renvoyées par les services actifs.
* **Zéro dépendance externe :** Fonctionne uniquement avec la bibliothèque standard de Python 3.

## Prérequis

* **Python 3.x** (aucune installation via `pip` n'est nécessaire).

## Options disponibles

| Argument | Description | Obligatoire |
| :--- | :--- | :---: |
| `--host <IP>` | Adresse IP ou nom d'hôte de la machine cible | Oui |
| `--port <PORT>` | Scanne un seul port spécifique (ex: `80`) | Non* |
| `--port_range <DEBUT-FIN>` | Scanne une plage de ports (ex: `1-1000`) | Non* |
| `-h`, `--help` | Affiche le message d'aide | Non |

*\*Note : `--port` et `--port_range` sont mutuellement exclusifs. Si aucune option n'est précisée, le script scanne tous les ports (`1-65535`).*

## Exemples

### Scanner tous les ports (1 à 65535) d'une machine
```bash
python3 scan_machine.py --host 192.168.1.10
```

### Scanner une plage de ports précise
```bash
python3 scan_machine.py --host 192.168.1.10 --port_range 20-1024
```

### Scanner un port unique
```bash
python3 scan_machine.py --host 127.0.0.1 --port 3306
```
