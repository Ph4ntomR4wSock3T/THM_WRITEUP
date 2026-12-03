from queue import Queue
import socket
import threading
import argparse

red="\033[1;31m"
green="\033[1;32m"
blue="\033[1;34m"
end="\033[0m"

parser=argparse.ArgumentParser(description="SCAN")
parser.add_argument("--host",required=True,help="entrez l'ip du machine a scanner",metavar="")
group=parser.add_mutually_exclusive_group()
group.add_argument("--port",type=int,help="entrez le port du machine a scanner")
group.add_argument("--port_range",help="entrez la range de port a scanner")
args=parser.parse_args()
target=args.host
port=args.port
port_range=args.port_range

list_port=Queue()
etat_write=(
	threading.Lock()
)
def scanner():
	while True:
		port_scan=list_port.get()
		try:
			with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as f:
				f.settimeout(1)
				result=f.connect_ex((target,port_scan))
				if result == 0:
					try:
						service=socket.getservbyport(port_scan,"tcp")
					except OSError:
						service="inconnu"
					try:
						raw_banner=f.recv(1024).decode(errors="ignore")
						banner="".join(c for c in raw_banner if c.isprintable()).strip()
					except Exception:
						banner=""
					with etat_write:
						info_banner=f" banniere {banner} " if banner else ""
						
						print(f"{blue} Port{end} : {green}{port_scan:<7}{end}   {blue}Etat{end} : {green}ouvert{end}    |     {blue}service{end} {green}{service}{info_banner} {end}")
		except Exception:
			pass
		finally:
			list_port.task_done()
if port:
	list_port.put(port)
elif port_range:
	deb,fin=port_range.split("-")
	for i in range(int(deb),int(fin)+1):
		list_port.put(i)
else:
	for i in range(1,65536):
		list_port.put(i)

for _ in range (100):
	t=threading.Thread(target=scanner,daemon=True)
	t.start()
list_port.join()
print(f"{blue} Scan termine {end}")
print(f"{blue} \t \t R4wSockeT {end}")
