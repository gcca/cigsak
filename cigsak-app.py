from sanic import Sanic, response

import cigsak.handlers

app = Sanic("cigsak", env_prefix="CS_")

app.blueprint(cigsak.handlers.bp_datetime)
app.blueprint(cigsak.handlers.bp_mermaid)


@app.get("/")
async def index(_):
    return response.json("😎")
