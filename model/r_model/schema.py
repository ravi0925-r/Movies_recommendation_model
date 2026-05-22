from pydantic import BaseModel,Field
from typing import List,Annotated,Literal,Optional

class genre(BaseModel):
    id:int
    name:str

class production_company(BaseModel):
    id:int
    name:str
    origin_country:str

class production_country(BaseModel):
    name:str

class spoken_language(BaseModel):
    name:str


class MovieRecommend(BaseModel):
    title: str = Field(..., description="Movie title")

    duration: int = Field(
        ...,
        description="Movie duration in minutes"
    )

    votes: float = Field(
        ...,
        description="Movie vote count or popularity"
    )

    description: str = Field(
        ...,
        description="Movie description"
    )

    writers: str = Field(
        ...,
        description="Movie writers"
    )

    directors: str = Field(
        ...,
        description="Movie directors"
    )

    stars: str = Field(
        ...,
        description="Movie stars"
    )

    genres: str = Field(
        ...,
        description="Movie genres"
    )

    languages: str = Field(
        ...,
        description="Movie language"
    )

    release_date: int = Field(
        ...,
        description="Movie release year"
    )

    tags: str = Field(
        ...,
        description="Combined movie tags"
    )


class UserSearch(BaseModel):
    title: str = Field(
        ...,
        description="Enter movie title",
        example="Titanic"
    )

