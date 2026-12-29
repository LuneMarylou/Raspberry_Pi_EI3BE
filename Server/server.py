import uvicorn
import sqlite3
from fastapi import FastAPI, Path, Query, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates


app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory = "templates")

def testing(request : Request,name, context):
    return templates.TemplateResponse(
        request,
        name,
    context)

@app.get("/", response_class=HTMLResponse)

async def home(request : Request):
    explication = {'para' : "Bienvenue sur la page home de notre station météo, vous avez accès ci dessous aux boutons pour naviguer entre les différentes pages",
                    'page' : "home"}
    return templates.TemplateResponse(
        request = request,
        name = 'the_template.html',
    context = { 'title' : 'Station Météo', 'explication' : explication, 'home' : True})


@app.get("/about", response_class=HTMLResponse)
async def about(request : Request):
    explication = {'para' : "Voici plus d'informations concernant notre projet",
                    'page' : "about"}
    return templates.TemplateResponse(
        request = request,
        name = 'the_template.html',
    context = { 'title' : 'Station Météo', 'explication' : explication, 'about' : True})

@app.get("/data", response_class=HTMLResponse)
async def data(request : Request):
    explication = {'para' : "les données",
                    'page' : "data"}
    return templates.TemplateResponse(
        request = request,
        name = 'the_template.html',
    context = { 'title' : 'Station Météo', 'explication' : explication, 'data' : True})


if __name__ == "__main__":
    uvicorn.run(app, host= "127.0.0.1", port = 8000)
