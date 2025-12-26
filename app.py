import streamlit as st
import sys
import os
import pandas as pd

# Add src to pythonpath
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from recommend import recommend_internships
from train_model import train_model

# Page Config
st.set_page_config(
    page_title="Internship Recommender",
    page_icon="🎓",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
    }
    .internship-card {
        padding: 1.5rem;
        border-radius: 10px;
        background-color: #f0f2f6;
        margin-bottom: 1rem;
        border-left: 5px solid #ff4b4b;
    }
    </style>
    """, unsafe_allow_html=True)

def main():
    st.title("🎓 Internship Recommender System")
    st.markdown("Find the perfect internship tailored to your skills and preferences.")
    
    # Check if models exist
    if not os.path.exists(os.path.join('models', 'tfidf.pkl')):
        st.warning("Models not found. Training models first...")
        with st.spinner("Training models..."):
            train_model()
        st.success("Models trained successfully! Please reload the page.")
        return

    # Sidebar Inputs
    with st.sidebar:
        st.header("📝 User Profile")
        
        skills = st.text_area("Skills (comma separated)", "Python, Machine Learning, Data Analysis")
        
        interest_options = [
            "Software Development", "Data Science", "Marketing", "Finance", 
            "Human Resources", "Engineering", "Consulting", "Operations"
        ]
        interest = st.selectbox("Area of Interest", interest_options)
        
        education_options = [
            "B.Tech CS", "B.Tech ME", "B.Tech EE", "B.Tech Civil", "B.Tech Chemical",
            "BCA", "MCA", "B.Sc", "M.Sc", "B.Com", "MBA", "Diploma", "Any Graduate"
        ]
        education = st.selectbox("Education", education_options)
        
        location = st.text_input("Preferred Location", "Remote")
        
        min_stipend = st.slider("Minimum Stipend (₹)", 0, 50000, 5000, 1000)
        
        mode = st.radio("Preferred Mode", ["Any", "Remote", "On-site", "Hybrid"], index=0)
        
        search_btn = st.button("Find Internships", type="primary")

    # Main Content
    if search_btn:
        user_profile = {
            'skills': skills,
            'interest': interest,
            'education': education,
            'location': location if location.lower() != 'any' else '',
            'min_stipend': min_stipend,
            'mode': mode if mode != 'Any' else ''
        }
        
        with st.spinner("Searching for best matches..."):
            recommendations = recommend_internships(user_profile, top_n=10)
        
        if recommendations:
            st.success(f"Found {len(recommendations)} matching internships!")
            
            for r in recommendations:
                st.markdown(f"""
                <div class="internship-card">
                    <h3>{r['Title']}</h3>
                    <p><strong>Company:</strong> {r['CompanyName']}</p>
                    <p><strong>📍 Location:</strong> {r['Location']} ({r['Mode']}) | <strong>💰 Stipend:</strong> ₹{r['Stipend']}</p>
                    <p><strong>Sector:</strong> {r['Sector']} | <strong>Skills Required:</strong> {r['Skills']}</p>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.error("No matching internships found. Try adjusting your filters (e.g., lower stipend or different location).")
            
    else:
        st.info("👈 Fill in your profile on the left to get started!")

if __name__ == "__main__":
    main()
