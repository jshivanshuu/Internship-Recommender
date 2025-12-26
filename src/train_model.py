import pandas as pd
import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def load_data(filepath):
    """Load the internship data."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    return pd.read_csv(filepath)

def combine_features(row):
    """Combine relevant features into a single string."""
    return str(row['Title']) + ' ' + str(row['Sector']) + ' ' + str(row['Education']) + ' ' + str(row['Skills']) + ' ' + str(row['Location'])

def preprocess_data(input_file='data/internships.csv', output_file='data/processed_internships.csv'):
    """Clean data and save processed dataframe."""
    
    print("Loading data...")
    df = load_data(input_file)
    
    # Fill NaN values with empty string
    features = ['Title', 'Sector', 'Education', 'Skills', 'Location']
    for feature in features:
        df[feature] = df[feature].fillna('')
    
    print("Combining features...")
    df['combined_features'] = df.apply(combine_features, axis=1)
    
    # Save processed dataframe
    print(f"Saving processed data to {output_file}...")
    df.to_csv(output_file, index=False)
    
    print("Preprocessing complete!")

def train_model(data_file='data/processed_internships.csv', models_dir='models'):
    """Train TF-IDF model and save artifacts."""
    
    if not os.path.exists(data_file):
        print(f"{data_file} not found. Running preprocessing...")
        preprocess_data()
    
    print("Loading processed data...")
    df = pd.read_csv(data_file)
    
    # Initialize TF-IDF Vectorizer
    print("Vectorizing data...")
    tfidf = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf.fit_transform(df['combined_features'].fillna(''))
    
    # Calculate Cosine Similarity
    print("Calculating similarity matrix...")
    similarity_matrix = cosine_similarity(tfidf_matrix)
    
    # Save models
    if not os.path.exists(models_dir):
        os.makedirs(models_dir)
        
    print(f"Saving models to {models_dir}...")
    with open(os.path.join(models_dir, 'tfidf.pkl'), 'wb') as f:
        pickle.dump(tfidf, f)
        
    with open(os.path.join(models_dir, 'similarity_matrix.pkl'), 'wb') as f:
        pickle.dump(similarity_matrix, f)

    with open(os.path.join(models_dir, 'tfidf_matrix.pkl'), 'wb') as f:
        pickle.dump(tfidf_matrix, f)
        
    print("Training complete!")

if __name__ == "__main__":
    # Ensure we are running from the project root or adjust paths
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.chdir(base_dir)
    
    train_model()
