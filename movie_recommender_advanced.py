# 🎬 Advanced Movie Recommendation System

print("🎥 Welcome to the Advanced Movie Recommendation System!\n")

# Movie dataset (Movie → Genres)
movies = {
    "Inception": ["sci-fi", "thriller"],
    "Interstellar": ["sci-fi", "drama"],
    "The Dark Knight": ["action", "thriller"],
    "Titanic": ["romance", "drama"],
    "The Conjuring": ["horror", "thriller"],
    "Avengers: Endgame": ["action", "sci-fi"],
    "La La Land": ["romance", "musical"],
    "Joker": ["drama", "thriller"],
    "Frozen": ["animation", "family"],
    "The Matrix": ["action", "sci-fi"],
    "Annabelle": ["horror", "thriller"],
    "Shutter Island": ["thriller", "mystery"],
    "Gravity": ["sci-fi", "drama"]
}

# Get movie name from user
user_movie = input("Enter a movie you like: ").title().strip()

if user_movie not in movies:
    print("\n❌ Movie not found in database. Please try another one!")
else:
    print(f"\n🎯 Because you liked '{user_movie}', you might also enjoy:\n")
    user_genres = movies[user_movie]
    recommendations = []

    # Compare genres of user movie with others
    for movie, genres in movies.items():
        if movie != user_movie and any(g in user_genres for g in genres):
            recommendations.append(movie)

    if recommendations:
        for rec in recommendations:
            print("👉", rec)
    else:
        print("No similar movies found — try a more popular one!")
