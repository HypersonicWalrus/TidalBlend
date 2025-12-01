import requests
import base64
cred = open("cred.txt")
ClientID = cred.readline().strip("\n")
ClientSecret = cred.readline().strip("\n")
TestString = ClientID + ":" + ClientSecret
B64Client = base64.b64encode(TestString.encode("ascii")).decode("ascii")

headers = {"Authorization":"Basic " + B64Client
           , "Accept": "application/json"
           , "Content-Type": "application/x-www-form-urlencoded"}
data = {"grant_type": "client_credentials"}
url = "https://auth.tidal.com/v1/oauth2/token"
response = requests.post(url, data=data, headers=headers)
print(response.text)