from typing import List

import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter


# =========================
# Fake Database
# =========================

BOOKS = [
    {"id": 1, "title": "FastAPI Guide", "author": "John"},
    {"id": 2, "title": "GraphQL Intro", "author": "Mary"},
]


# =========================
# GraphQL Types
# =========================

@strawberry.type
class Book:
    id: int
    title: str
    author: str


# =========================
# Query
# =========================

@strawberry.type
class Query:

    @strawberry.field
    def books(self) -> List[Book]:
        return [Book(**book) for book in BOOKS]

    @strawberry.field
    def book(self, id: int) -> Book | None:
        found = next((b for b in BOOKS if b["id"] == id), None)

        if not found:
            return None

        return Book(**found)


# =========================
# Mutation
# =========================

@strawberry.type
class Mutation:

    @strawberry.mutation
    def create_book(self, title: str, author: str) -> Book:
        new_book = {
            "id": len(BOOKS) + 1,
            "title": title,
            "author": author,
        }

        BOOKS.append(new_book)

        return Book(**new_book)


# =========================
# Schema
# =========================

schema = strawberry.Schema(
    query=Query,
    mutation=Mutation,
)

graphql_app = GraphQLRouter(schema)


# =========================
# FastAPI App
# =========================

app = FastAPI()

app.include_router(graphql_app, prefix="/graphql")


@app.get("/")
def root():
    return {"message": "FastAPI + Strawberry GraphQL"}
