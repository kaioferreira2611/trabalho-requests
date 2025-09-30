import requests

url = 'https://68cbed5e716562cf5075a2ff.mockapi.io/Restaurante'

pedido1 = {
    'nome': 'Pizza Margherita',
    'bebida': 'Coca-Cola',
    'mesa': '1'
}
requests.post(url, json=pedido1)


pedido2 = {
    'nome': 'Hambúrguer Suculento',
    'bebida': 'Suco de Laranja',
    'mesa': '2'
}
requests.post(url, json=pedido2)


pedido3 = {
    'nome': 'Feijoada Tradicional',
    'bebida': 'Água Mineral',
    'mesa': '3'
}
requests.post(url, json=pedido3)


pedido4 = {
    'nome': 'Pizza Margherita',
    'bebida': 'Coca-Cola',
    'mesa': '4'
}
requests.post(url, json=pedido4)


pedido5 = {
    'nome': 'Hambúrguer Suculento',
    'bebida': 'Coca-Cola',
    'mesa': '5'
}
requests.post(url, json=pedido5)
