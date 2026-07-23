import random

# Sample dataset: users and their preferences
users = {
    "Alice": {"Inception", "Interstellar", "The Matrix"},
    "Bob": {"The Matrix", "John Wick", "Avengers"},
    "Charlie": {"Interstellar", "Titanic", "Avatar"},
    "David": {"John Wick", "Avengers", "Iron Man"}
}

# Content-based filtering: recommend similar items based on user's history
def content_based_recommend(user, item_features):
    recommendations = set()
    for item in users[user]:
        if item in item_features:
            recommendations.update(item_features[item])
    return recommendations - users[user]

# Collaborative filtering: recommend items liked by similar users
def collaborative_filtering(user):
    target_items = users[user]
    similarity_scores = {}
    
    for other_user, items in users.items():
        if other_user != user:
            # Jaccard similarity
            similarity = len(target_items & items) / len(target_items | items)
            similarity_scores[other_user] = similarity
    
    # Find most similar user
    most_similar_user = max(similarity_scores, key=similarity_scores.get)
    return users[most_similar_user] - target_items

# Example item features (content-based)
item_features = {
    "Inception": {"Interstellar", "The Matrix"},
    "Interstellar": {"Inception", "Avatar"},
    "The Matrix": {"Inception", "John Wick"},
    "John Wick": {"The Matrix", "Avengers"},
    "Avengers": {"Iron Man", "John Wick"},
    "Titanic": {"Avatar"},
    "Avatar": {"Interstellar", "Titanic"},
    "Iron Man": {"Avengers"}
}

# Test recommendations
user = "Alice"
print(f"Content-based recommendations for {user}: {content_based_recommend(user, item_features)}")
print(f"Collaborative filtering recommendations for {user}: {collaborative_filtering(user)}")
