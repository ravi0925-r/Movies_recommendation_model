from load_data.data_load import load_data
from r_model.schema import UserSearch
from sklearn.metrics.pairwise import cosine_similarity

dataset , data_index , tf_model , tf_metrix = load_data()
def predict(movie: UserSearch):

    movie_name = movie.title

    filtered_movie = dataset[
        dataset['title'].str.lower() == movie_name.lower()
    ]

    if filtered_movie.empty:
        return {"error": "Movie not found"}

    index = filtered_movie.index[0]

    movie_vector = tf_metrix[index:index + 1]

    similarity = cosine_similarity(movie_vector, tf_metrix)

    similar_movies = similarity[0]

    movie_indices = similar_movies.argsort()[-11:-1][::-1]

    recommendations = dataset.iloc[movie_indices]

    return recommendations.to_dict(orient='records')

def search_movie(movie: UserSearch):

    movie_name = movie.title

    filtered_movie = dataset[
        dataset['title'].str.lower() == movie_name.lower()
    ]

    if filtered_movie.empty:
        return {"error": "Movie not found"}

    return filtered_movie.to_dict(orient='records')[0]
