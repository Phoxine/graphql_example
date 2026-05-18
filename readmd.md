
# GraphQL Example

This repository is a small example project demonstrating a GraphQL API implemented with a simple Python web application (see `app/main.py`). The project includes Docker support for quick startup and testing.

Purpose: show a minimal GraphQL schema with basic Query and Mutation operations and how to call them using curl or a GraphQL client.

## Features
- Minimal GraphQL schema (query a book, create a book)
- Docker Compose setup for easy local testing

## Requirements
- Docker and Docker Compose (for containerized run)
- Python dependencies listed in `requirements.txt`

## Quick start (with Docker Compose)

```bash
docker compose up
```

GraphQL Playground will be available at `http://localhost:8000/graphql` for interactive testing.

## Example GraphQL requests

### Query example — fetch a single book

```graphql
query {
    book(id: 1) {
    id
    title
    author
    }
}
```

Send the Query with curl:

```bash
curl -X POST http://localhost:8000/graphql \
    -H "Content-Type: application/json" \
    -d '{"query":"query { book(id: 1) { id title author } }"}'
```

### Mutation example — create a new book

```graphql
mutation {
    createBook(title: "New Book", author: "Author Name") {
    id
    }
}
```

Send the Mutation with curl:

```bash
curl -X POST http://localhost:8000/graphql \
    -H "Content-Type: application/json" \
    -d '{"query":"mutation { createBook(title: \"New Book\", author: \"Author Name\") { id } }"}'
```

## Project structure (key files)
- `app/main.py`: application entry and GraphQL schema
- `requirements.txt`: Python dependencies
- `compose.yaml`, `dockerfile`: container configuration
