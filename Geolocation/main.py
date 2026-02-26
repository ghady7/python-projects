from urllib import parse, request
import json

address = input("Enter location: ")
base_url = 'http://py4e-data.dr-chuck.net/opengeo?'
url = base_url + parse.urlencode({'q': address})

print('Retrieving', url)

with request.urlopen(url) as response:
    data = response.read().decode()

print('Retrieved', len(data), 'characters')

json_data = json.loads(data)

plus_code = json_data['features'][0]['properties']['plus_code']
print('Plus code', plus_code)
