from elasticsearch import Elasticsearch

def get_es_client():
    return Elasticsearch(
        "http://elasticsearch:9200",
        basic_auth=("fastapi_user", "YOUR_ES_PASSWORD"),
        verify_certs=False
    )
