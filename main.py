import graphene
from fastapi import FastAPI
from starlette.graphql import GraphQLApp

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

from schema import Query, Mutation

app = FastAPI()


app.add_route('/graphql', GraphQLApp(schema=graphene.Schema(query=Query, mutation=Mutation)))

@app.get('/')
def ping():
    return {'ping': 'pong'}