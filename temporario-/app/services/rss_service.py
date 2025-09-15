import requests
import xmltodict

URLS = [
    "https://www.gov.br/saude/pt-br/assuntos/saude-de-a-a-z/s/saude-do-homem/publicacoes/publicacoes/RSS"
]

def buscar_rss():
    resultados = []
    for url in URLS:
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                rss_dict = xmltodict.parse(response.content)
                # O RSS 1.0 (RDF) usa um formato diferente.
                # A lista de itens está diretamente sob a tag 'rdf:RDF'
                items = rss_dict.get('rdf:RDF', {}).get('item', [])
                if isinstance(items, dict):
                    items = [items]
                resultados.extend(items)
            else:
                resultados.append({"error": f"Não foi possível acessar {url}"})
        except requests.exceptions.RequestException as e:
            resultados.append({"error": f"Erro ao acessar {url}: {str(e)}"})
    return resultados