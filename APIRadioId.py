import requests
# En este ejemplo se emplea la librería requests hacia un sitio publico en internet
# desde donde se extra el listado actualizado de radio aficionados con licencia digital
# la librería requests se debe instalar usando 'pip install requests' desde la consola
# o terminal ('cmd' en windows).


url = "https://radioid.net"

# Más información detallada se puede encontrar en el sitio oficial
# docs http://docs.python-requests.org/en/master/

response = requests.get(url+"/api/dmr/repeater/?city=Santiago")

# el siguiente print toma la respuesta y la despliega en un formato estandar del 
# tipo json.
print (response.json())