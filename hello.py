'''name = "Anmol"
print("Hello World!")
print("Hello ",name)'''

import requests 

response = requests.get("https://api.github.com")
print (response.status_code)
