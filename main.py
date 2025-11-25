import datetime

import requests
import datetime as dt

pixela_end_poinr_url="https://pixe.la/v1/users"
token="andre12345"
user_name="andrehabit"

users_parameters={
    "token": token,
    "username": user_name,
    "agreeTermsOfService":"yes",
    "notMinor": "yes",
}
# response=requests.post(url=pixela_end_poinr_url,json=users_parameters)
# response.raise_for_status()
# print(response.text)
graph_end_point=f"https://pixe.la/v1/users/{user_name}/graphs"
headers={
    "X-USER-TOKEN":token
}
grap_id="andregraph1"
graph_parameters={
    "id":grap_id,
    "name":"andrehabittrack",
    "unit":"commit",
    "type":"float",
    "color":"ajisai",
}
# response=requests.post(url=graph_end_point,json=graph_parameters,headers=headers)
# print(response.text)
post_on_graph_end_point=f"https://pixe.la/v1/users/{user_name}/graphs/{grap_id}"
today=dt.datetime.now()

post_on_graph={
    "date":today.strftime("%Y%m%d"),
    "quantity":"12",
}
# response=requests.post(url=post_on_graph_end_point,json=post_on_graph,headers=headers)
# print(response.text)
update_end_point=f"https://pixe.la/v1/users/{user_name}/graphs/{grap_id}/{today.strftime("%Y%m%d")}"
update_pixel_parameters={
    "quantity":"7",
}
response=requests.put(url=update_end_point,json=update_pixel_parameters,headers=headers)
print(response.text)