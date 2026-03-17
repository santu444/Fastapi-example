from fastapi import FastAPI
from pydantic_settings import BaseSettings
from . import model,schemas,utilities
from .database import engine
from .router import post, user,votes
from .router import auth
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from fastapi.middleware.cors import CORSMiddleware




app = FastAPI()
origins = ["www.google.com", "www.youtube.com", "www.facebook.com", "www.twitter.com", "www.linkedin.com", "www.instagram.com", "www.reddit.com", "www.pinterest.com", "www.tumblr.com", "www.flickr.com", "www.vimeo.com", "www.dailymotion.com", "www.soundcloud.com", "www.spotify.com", "www.apple.com", "www.microsoft.com", "www.amazon.com", "www.netflix.com", "www.hulu.com", "www.disneyplus.com"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


BASE_DIR = Path(__file__).resolve().parent

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

app.mount("/index", StaticFiles(directory=BASE_DIR / "static"), name="static")
app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(votes.router)

#model.Base.metadata.create_all(bind=engine)

    








