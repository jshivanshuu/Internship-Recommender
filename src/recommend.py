import pandas as pd
import pickle
import os
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def load_resources(models_dir='models', data_file='data/processed_internships.csv'):
    """Load the necessary resources."""
    try:
        with open(os.path.join(models_dir, 'tfidf.pkl'), 'rb') as f:
            tfidf = pickle.load(f)
        with open(os.path.join(models_dir, 'tfidf_matrix.pkl'), 'rb') as f:
            tfidf_matrix = pickle.load(f)
        df = pd.read_csv(data_file)
        return tfidf, tfidf_matrix, df
    except FileNotFoundError as e:
        print(f"Error loading resources: {e}")
        return None, None, None

def recommend_internships(user_profile, top_n=5, models_dir='models', data_file='data/processed_internships.csv'):
    """
    Recommend internships based on user profile.
    
    user_profile: dict containing 'skills', 'interest', 'education', 'location', 'min_stipend', 'mode'
    """
    tfidf, tfidf_matrix, df = load_resources(models_dir, data_file)
    
    if tfidf is None:
        return []
        
    # Construct query string
    # Combining skills, interest (which maps to sector/title conceptually), and education
    query_text = f"{user_profile.get('interest', '')} {user_profile.get('skills', '')} {user_profile.get('education', '')} {user_profile.get('location', '')}"
    
    # Transform query
    query_vec = tfidf.transform([query_text])
    
    # Calculate similarity
    similarity_scores = cosine_similarity(query_vec, tfidf_matrix).flatten()
    
    # Rank indices
    ranked_indices = np.argsort(similarity_scores)[::-1]
    
    results = []
    
    for idx in ranked_indices:
        if len(results) >= top_n:
            break
            
        row = df.iloc[idx]
        
        # Apply Filters
        
        # Location Filter (exact match or if user didn't specify)
        if user_profile.get('location') and user_profile['location'].lower() != 'remote':
             # If user specifies a location (e.g. Pune), we check if internship is in that location OR is Remote (optional, but often desired)
             # Here strict filtering: if input is Pune, internship must be Pune.
             if row['Location'].lower() != user_profile['location'].lower():
                 continue
        
        # Mode Filter
        if user_profile.get('mode'):
            if row['Mode'].lower() != user_profile['mode'].lower():
                continue
                
        # Stipend Filter
        if user_profile.get('min_stipend'):
            try:
                if float(row['Stipend']) < float(user_profile['min_stipend']):
                    continue
            except ValueError:
                pass # Skip stipend check if data is invalid
                
        results.append(row.to_dict())
        
    return results

if __name__ == "__main__":
    # Test
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.chdir(base_dir)

    test_profile = {
        'skills': 'Python',
        'interest': 'Software',
        'education': 'B.Tech CS',
        'location': 'Pune',
        'min_stipend': 10000,
        'mode': 'On-site'
    }
    
    recommendations = recommend_internships(test_profile)
    print(f"Top recommendations for {test_profile}:")
    for r in recommendations:
        print(f"- {r['Title']} at {r['CompanyName']} ({r['Location']}, {r['Mode']}) - Stipend: {r['Stipend']}")
