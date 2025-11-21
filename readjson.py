import json
file = open('sample.json','r')
data = file.read()
alldata = json.loads(data)
for a in alldata:
     print(a['name'], '--> ',a['id'])