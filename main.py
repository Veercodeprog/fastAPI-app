posts: list[dict] = [
{
    "id": 1,
    "author": "veer pratap",
    "title" : "FastAPI is awesome",
    "content": "This framework is really easy to use and super fast",
    "date_posted": "April 20 2025"
},
{
    "id": 1,
    "author": "jane doe",
    "title" : "python is  great for developers",
    "content": "python is great language ",
    "date_posted": "April 20 2025"
}
]

from fastapi import FastAPI,Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
app=FastAPI()

templates =Jinja2Templates(directory="templates")
@app.get("/", include_in_schema= False)
@app.get("/posts", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(request,"home.html",{"posts":posts, "title" :"Home"}) 

@app.get("/api/posts")
def get_posts():
    return posts
