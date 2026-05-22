from fastapi import FastAPI,HTTPException
from r_model.schema import MovieRecommend,UserSearch
from ml_logic.ml_logic import predict,search_movie

app = FastAPI()

@app.get('/')
def home_end():
    return {'message':'welcome to the movie recommendation api'}

@app.post('/recommend',response_model=list[MovieRecommend])
def recommend_movie(show_movie:UserSearch):

    movie = predict(show_movie)
    return movie

@app.post('/search', response_model=MovieRecommend)
def get_movie(movie: UserSearch):

    result = search_movie(movie)

    return result