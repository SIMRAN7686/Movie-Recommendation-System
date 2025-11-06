# 🎬 Movie Recommendation System (Content-based)

print("🎥 Welcome to the Movie Recommendation System!\n")

# Movie dataset (Title → Genre)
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
    "The Matrix": ["action", "sci-fi"]
}

# Ask user for a favorite genre
user_genre = input("Enter your favorite genre (e.g., action, romance, sci-fi, horror): ").lower().strip()

# Find matching movies
recommended = [title for title, genres in movies.items() if user_genre in genres]

if recommended:
    print("\n🎯 Recommended Movies for you:")
    for movie in recommended:
        print("👉", movie)
else:
    print("\n❌ Sorry, no movies found for that genre. Try another one!")
