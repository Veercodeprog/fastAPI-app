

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

from fastapi import FastAPI,Request, HTTPException,status
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
app=FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates =Jinja2Templates(directory="templates")

@app.get("/", include_in_schema= False, name = "home")
@app.get("/posts", include_in_schema=False, name= "posts")
def home(request: Request):
    return templates.TemplateResponse(request,"home.html",{"posts":posts, "title" :"Home"}) 

@app.get("/api/posts/{post_id}")
def get_posts(post_id: int):
    for post in posts:
        if post.get("id")==post_id:
            return post
    raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail="Post Not Found")
