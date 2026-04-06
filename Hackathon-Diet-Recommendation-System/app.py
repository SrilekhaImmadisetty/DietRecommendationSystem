import streamlit as st
import recommender
from recommender import * 
import streamlit as st




st.markdown("""
<style>
/* Background */
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
}

/* Main title */
h1 {
    color: #F9F871;
    text-align: center;
}

/* Subtitles */
h3 {
    color: #FFD369;
}

/* Selectbox & inputs */
div[data-baseweb="select"] > div {
    background-color: #1f2937;
    color: white;
    border-radius: 10px;
}

input {
    background-color: #1f2937 !important;
    color: white !important;
    border-radius: 10px;
}

/* Button */
.stButton > button {
    background: linear-gradient(90deg, #ff512f, #dd2476);
    color: white;
    font-weight: bold;
    border-radius: 12px;
    padding: 10px 24px;
    border: none;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #dd2476, #ff512f);
}

/* Output box */
.result-box {
    background-color: #111827;
    padding: 20px;
    border-radius: 15px;
    margin-top: 20px;
    box-shadow: 0px 0px 20px rgba(255,255,255,0.05);
}
</style>
""", unsafe_allow_html=True)



st.set_page_config(page_title="Food Recommendation System", layout="centered")

st.title("🥗 Health-Based Food Recommendation System")
st.markdown("<h3 style='text-align:center'>Hybrid Recommendation using Content-Based + Collaborative Filtering</h3>",
    unsafe_allow_html=True)

condition = st.selectbox(
    "Select Health Condition",
    ["Diabetes", "High BP", "Low BP", "Cholesterol", "Healthy"]
)

weight = st.number_input("Enter your weight (kg)", 30, 150, step=1)

food = st.selectbox(
    " 🍽️ Select Food Item",
    sorted(users[FOOD].dropna().unique())
)

if st.button("Get Recommendation"):
    st.markdown("<div class='result-box'>", unsafe_allow_html=True)

    if condition == "Diabetes":
        recommender.diabetes_module(food, weight)
        

    elif condition == "High BP":
        recommender.high_bp_module(food, weight)
        

    elif condition == "Low BP":
        recommender.low_bp_module(food, weight)
        

    elif condition == "Cholesterol":
        recommender.cholesterol_module(food,weight)
        

    else:
        recommender.healthy_food_checker(food, weight)

    
    st.markdown("</div>", unsafe_allow_html=True)
        
