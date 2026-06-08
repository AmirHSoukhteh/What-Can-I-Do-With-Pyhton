import requests
from datetime import datetime

TOKEN = "Enter here You'r own Token( just type something)" # Example: asldfjafu452
USERNAME = "Enter username that you want here"
GRAPH_ID = "graph" # You can change it or leave it

today_yyyymmdd = datetime.now().strftime("%Y%m%d")
pixela_endpoint = "https://pixe.la/v1/users"

user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes"
}

# response = requests.post(url=pixela_endpoint, json=user_params)
# print(response.text)

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
    "id": GRAPH_ID,
    "name": "Reading Graph",
    "unit": "Page",
    "type": "int",
    "color": "sora"
}

headers = {
    "X-USER-TOKEN": TOKEN
}

# response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# print(response.text)

graph_creation_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}"

pixel_config = {
    "date": today_yyyymmdd,
    "quantity": input("How many pages did you read today?: "),   
}


response = requests.post(url=graph_creation_endpoint, json=pixel_config, headers=headers)
print(response.text)












 