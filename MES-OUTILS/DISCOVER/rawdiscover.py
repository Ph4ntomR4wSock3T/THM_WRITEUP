import os
import ctypes
import sys
import argparse
import threading
import time
import ipaddress
import json
from rich.console import Console
from rich.table import Table
from rich.live import Live
from scapy.all import sendp,sniff,conf,get_if_addr,Ether,ARP

parser = argparse.ArgumentParser(description="outil de decouverte d'hotes via ARP")
parser.add_argument("-i",default = conf.iface , help = "Interface reseau a utiliser par default (interface active)", metavar = "")
parser.add_argument("-r",default = 24,help = "Masque en notation CIDR ex  24 ou 16 default ( 24 )" ,metavar ="")
parser.add_argument("-o",help="chemin du fichier pour exporter les resultat ex ( scan.json ) ", metavar ="")
arg = parser.parse_args()

interface = arg.i
masque = arg.r
fichier = arg.o
ip = get_if_addr(interface)
net = ipaddress.IPv4Network(f"{ip}/{masque}",strict =False)

console = Console()
table = Table(title = "R4wSock3T discover")
table.add_column("IP",justify="center")
table.add_column("MAC",justify="center")
table.add_column("INDENTIFIANT",justify="center")


def verif_priv():
	try:
		is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0
	except AttributeError:
		is_admin = os.geteuid() == 0
	if not is_admin:
		print("Veuillez executer ce script en tant que root || Administrator")
		sys.exit(1)
verif_priv()

def verification(fichier):
	if not fichier:
		return
	if fichier and os.path.exists(fichier):
		console.print(f"le fichier existe deja")
		sys.exit(1)
	dossier = os.path.dirname(fichier)
	if dossier and not os.path.exists(dossier):
		console.print(f"le dossier n'existe pas")
		sys.exit(1)
verification(fichier)

appareils = set()
resultats = []

def getIdMac(mac):
	try:
		return conf.manufdb._get_manuf(mac)
	except Exception :
		return "Inconnu"
		
def sendpacket():
	packet = Ether(dst="ff:ff:ff:ff:ff:ff")/ARP(pdst=str(net))
	while True:
		sendp(packet,verbose=False,iface=interface)
		time.sleep(5)

def sniffpacket(packet):
	if packet.haslayer(ARP) and packet[ARP].op == 2:
		ip = packet[ARP].psrc
		mac = packet[ARP].hwsrc
		if ip not in appareils:
			appareils.add(ip)
			resultats.append({"ip":ip,"mac":mac,"identifiant":getIdMac(mac)})
			table.add_row(ip,mac,getIdMac(mac))
			
t = threading.Thread(target=sendpacket,daemon=True)
t.start()
try:
	with Live(table,refresh_per_second = 4):
		sniff(iface=interface,filter="arp",prn=sniffpacket,store=False)
except KeyboardInterrupt:
	pass
finally:
	console.print("[bold yellow] [*] Scan Arreter [/bold yellow]")
	if fichier : 
		with open(fichier,"w",encoding="utf-8") as f:
			json.dump(resultats,f,indent = 4,ensure_ascii=False)
			console.print(f"[bold green] [+] {len(resultats)} Appareils enregistre dans {fichier} [/bold green] ")
			
	
	
