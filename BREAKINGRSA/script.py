with open("id_rsa_hex","r") as f:
 data = f.read()
nvdata = data.replace(":","").replace("\n","").replace(" ","")
number = int(nvdata,16)
print(f"\n 10 dernier chiffre : {str(number)[-10:]}")
