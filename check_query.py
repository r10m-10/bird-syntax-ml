import requests
params = {
    'query': 'gen:Parus sp:minor type:"call"',
    'key': '6ed1a6293f5c07fbceea1b941fee2548b44fd08c',
    'per_page': 500
}
req = requests.Request('GET', 'https://xeno-canto.org/api/3/recordings', params=params)
prepared = req.prepare()
print(prepared.url)
