PROJECT_DIR := $(CURDIR)
CONTAINER = my-qdrant

qdrant-start:
	docker pull qdrant/qdrant && docker run -d --name $(CONTAINER) -p 6333:6333 -p 6334:6334 \
    -v "$(PROJECT_DIR)/qdrant_storage:/qdrant/storage:z" \
    qdrant/qdrant

qdrant-stop:
	docker stop $(CONTAINER) && docker rm -f $(CONTAINER)

PHONY: qdrant-start qdrant-stop