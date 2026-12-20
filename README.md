## Embeddings
Proyecto que realiza el proceso de carga de documentos en una base de datos vectorial
sobre la que se pueden hacer consultas de similitud.

### Requisitos
- Make: [documentacinón oficial](https://www.gnu.org/software/make/)
- Docker: [documentación oficial](https://docs.docker.com/get-docker/)
- uv: [documentacion oficial](https://docs.astral.sh/uv/)
- python 3.13

### Qdrant
[Documentacion](https://qdrant.tech/documentation/quickstart/)

Antes de ejecutar es necesario levantar el servidor local de Qdrant. Basta con ejecutar
el siguiente comando a través de make

start:
```bash
make qdrant-start
```

Una vez finalizado se podrá detener con el siguiente comando. Los datos no se pierden
stop:
```bash
make qdrant-stop
```

- REST API: localhost:6333
- Web UI: localhost:6333/dashboard
- GRPC API: localhost:6334

### Pinecone
https://www.pinecone.io/product/database/
Se necesita una cuenta de pinecone, que ofrece una capa gratuita, y crear una api_key.

### Ejecución

- para crear la BD
```bash
uv run main_vector_db.py
```
- Ejecutar consultas
```bash
uv run main_client_queries.py
```
