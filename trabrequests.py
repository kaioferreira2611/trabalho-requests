import requests

url_base = 'https://68cbed5e716562cf5075a2ff.mockapi.io/Restaurante'


pedido1 = {
    'nome': 'Pizza Margherita',
    'bebida': 'Coca-Cola',
    'mesa': '1'
}
response = requests.post(url_base, json=pedido1)
if response.status_code == 200 or response.status_code == 201:
    print('Pedido da mesa 1 realizado com sucesso!')
else:
    print('Erro no pedido da mesa 1')

pedido2 = {
    'nome': 'Hambúrguer Suculento',
    'bebida': 'Suco de Laranja',
    'mesa': '2'
}
response = requests.post(url_base, json=pedido2)
if response.status_code == 200 or response.status_code == 201:
    print('Pedido da mesa 2 realizado com sucesso!')
else:
    print('Erro no pedido da mesa 2')

pedido3 = {
    'nome': 'Feijoada Tradicional',
    'bebida': 'Água Mineral',
    'mesa': '3'
}
response = requests.post(url_base, json=pedido3)
if response.status_code == 200 or response.status_code == 201:
    print('Pedido da mesa 3 realizado com sucesso!')
else:
    print('Erro no pedido da mesa 3')

pedido4 = {
    'nome': 'Pizza Margherita',
    'bebida': 'Coca-Cola',
    'mesa': '4'
}
response = requests.post(url_base, json=pedido4)
if response.status_code == 200 or response.status_code == 201:
    print('Pedido da mesa 4 realizado com sucesso!')
else:
    print('Erro no pedido da mesa 4')

pedido5 = {
    'nome': 'Hambúrguer Suculento',
    'bebida': 'Coca-Cola',
    'mesa': '5'
}
response = requests.post(url_base, json=pedido5)
if response.status_code == 200 or response.status_code == 201:
    print('Pedido da mesa 5 realizado com sucesso!')
else:
    print('Erro no pedido da mesa 5')

pedido_id = '3'
url_put = f"{url_base}/{pedido_id}"

pedido_atualizado = {
    'nome': 'Pizza Margherita',
    'bebida': 'Suco de Laranja',
    'mesa': '3'
}






response = requests.put(url_put, json=pedido_atualizado)
if response.status_code == 200:
    print(f'Pedido {pedido_id} atualizado com sucesso!')
else:
    print(f'Erro ao atualizar pedido {pedido_id}: {response.status_code}')




pedido_id_delete = '2'
url_delete = f"{url_base}/{pedido_id_delete}"

response = requests.delete(url_delete)
if response.status_code == 200:
    print(f'Pedido {pedido_id_delete} deletado com sucesso!')
else:
    print(f'Erro ao deletar pedido {pedido_id_delete}: {response.status_code}')
