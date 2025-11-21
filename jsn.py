import json
data = {
    "username": "lrt-prod-WP",
    "password": "12345"
}
json_data = json.dumps(data)
#print(json_data)

convert_data = json.loads(json_data)
print(type(convert_data))