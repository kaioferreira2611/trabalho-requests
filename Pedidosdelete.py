import requests 

prato = input('digite o que voce quer')
pedido={
    'prato':prato,
    'bebida':'caldo de cana',
    'mesa':'6'
}

requests.post("https://68cbed5e716562cf5075a2ff.mockapi.io/Restaurante",pedido )