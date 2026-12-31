"""Application routes."""

from typing import Annotated, Literal
from fastapi import FastAPI, Query

from app.config.app import APP_NAME, DEBUG
from app.controller.home_controller import HomeController

app = FastAPI(title=APP_NAME, debug=DEBUG)

home_controller = HomeController()


@app.get("/")
def root() -> dict[str, str]:
    return home_controller.index()

@app.get("/hello/{name}")
def say_hello_world(name: str) -> dict[str, str]:
    return {"message": f"Hello {name}"}
