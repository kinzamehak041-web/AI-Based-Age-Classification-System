# name="Kinza"
# age="20"
# course="BSCS"
# print(name)
# print(age)
# print(course)
import requests
response=requests.get(input("enter your url"))
print("Enter url: ",response)
print(response.status_code)
print(response.ok)
print(response.text[:100])