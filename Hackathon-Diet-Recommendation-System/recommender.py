import streamlit as st
import pandas as pd

users = pd.read_csv("users.csv")
user_preferences = pd.read_csv("user_preferences.csv")

FOOD = 'Food_items'
FAT = 'Fats'
CARB = 'Carbohydrates'
SUGAR = 'Sugars'
SODIUM = 'Sodium'

def show_nutrition(row):
    st.write("### Nutrition Information")
    st.write({
        "Calories": row["Calories"],
        "Fats": row[FAT],
        "Carbohydrates": row[CARB],
        "Sugars": row[SUGAR],
        "Proteins": row["Proteins"],
        "Sodium": row[SODIUM]
    })


def collaborative_recommendation(weight, condition, current_food):

    similar_users = user_preferences[
        (abs(user_preferences['Weight'] - weight) <= 5) &
        (user_preferences['Condition'].str.lower() == condition.lower()) &
        (user_preferences['Preference'] == 'Like')
    ]

    if similar_users.empty:
        return []

    recommended = similar_users[
        similar_users['Food_items'] != current_food
    ]['Food_items'].unique()

    return list(recommended)
#--------------------------------------------------------------->
def diabetes_module(food, weight):

    row = users[users[FOOD].str.lower() == food.lower()]
    if row.empty:
        st.error("Food not found!")
        return
    row = row.iloc[0]

    # Weight limits
    if weight < 50:
        fat_limit, carb_limit, sugar_limit = 7.5, 22, 6
        category = "Underweight"
    elif 50 <= weight <= 70:
        fat_limit, carb_limit, sugar_limit = 8.57, 26.47, 8
        category = "Normal weight"
    else:
        fat_limit, carb_limit, sugar_limit = 10, 30, 10
        category = "Overweight"

    st.write(f"### User Weight: {weight} kg ({category})")

    reasons = []
    if row[FAT] > fat_limit: reasons.append("high fat")
    if row[CARB] > carb_limit: reasons.append("high carbohydrates")
    if row[SUGAR] > sugar_limit: reasons.append("high sugar")

    if reasons:
        st.error(f"{food} ❌ NOT recommended for Diabetes")
        st.write("Reason:", ", ".join(reasons))
    else:
        st.success(f"{food} ✅ recommended for Diabetes")

    show_nutrition(row)

    # Content-based
    st.write("### Content-Based Recommendations")
    content_rec = users[
        (users[FAT] <= fat_limit) &
        (users[CARB] <= carb_limit) &
        (users[SUGAR] <= sugar_limit)
    ][FOOD]
    st.write(content_rec.tolist())

    # Collaborative
    st.write("### Collaborative Recommendations")
    collab = collaborative_recommendation(weight, "diabetes", food)

    if not collab:
        st.warning("No collaborative recommendations found.")
    else:
        st.write(collab[:10])
#----------------------------------------------->

def high_bp_module(food, weight):

    row = users[users[FOOD].str.lower() == food.lower()]
    if row.empty:
        st.write("Food not found!")
        return
    row = row.iloc[0]

    # Weight limits
    if weight < 50:
        sodium_limit, fat_limit = 160, 9
        category = "Underweight"
    elif 50 <= weight <= 70:
        sodium_limit, fat_limit = 140, 8
        category = "Normal weight"
    else:
        sodium_limit, fat_limit = 120, 7
        category = "Overweight"

    st.write(f"\nUser Weight: {weight} kg ({category})")

    reasons = []
    if row[SODIUM] > sodium_limit: reasons.append("high sodium")
    if row[FAT] > fat_limit: reasons.append("high fat")

    if reasons:
        st.error(f"{food} ❌ NOT recommended for High BP")
        st.write("Reason:", ", ".join(reasons))
    else:
        st.success(f"{food} ✅ recommended for High BP")

    show_nutrition(row)

    # Content-based
    st.write("\nContent-Based Recommendations:")
    content_rec = users[
        (users[SODIUM] <= sodium_limit) &
        (users[FAT] <= fat_limit)
    ][FOOD]
    st.write("\n".join(content_rec.astype(str)))

    # Collaborative
    st.write("\nCollaborative Recommendations (Similar Users who preferred those food items):")
    collab = collaborative_recommendation(weight, "high bp", food)

    if len(collab) == 0:
        st.warning("No collaborative recommendations found.")
    else:
        for f in collab[:10]:
            st.write(".", f)

#------------------------------------------------------------------------>
def low_bp_module(food, weight):

    row = users[users[FOOD].str.lower() == food.lower()]
    if row.empty:
        st.write("Food not found!")
        return
    row = row.iloc[0]

    # Weight limits
    if weight < 50:
        sodium_min = 120
        category = "Underweight"
    elif 50 <= weight <= 70:
        sodium_min = 100
        category = "Normal weight"
    else:
        sodium_min = 90
        category = "Overweight"

    st.write(f"\nUser Weight: {weight} kg ({category})")

    if row[SODIUM] < sodium_min:
        st.error(f"{food} ❌ NOT recommended for Low BP (low sodium)")
    else:
        st.success(f"{food} ✅ recommended for Low BP")

    show_nutrition(row)

    # Content-based
    st.write("\nContent-Based Recommendations:")
    content_rec = users[users[SODIUM] >= sodium_min][FOOD]
    st.write("\n".join(content_rec.astype(str)))

    # Collaborative
    st.write("\nCollaborative Recommendations (Similar Users who preferred those food items):")
    collab = collaborative_recommendation(weight, "low bp", food)

    if len(collab) == 0:
        st.warning("No collaborative recommendations found.")
    else:
        for f in collab[:10]:
            st.write(".", f)

#-------------------------------------------------------------------------------------->
def cholesterol_module(food, weight):

    row = users[users[FOOD].str.lower() == food.lower()]
    if row.empty:
        st.write("Food not found!")
        return
    row = row.iloc[0]

    # Weight limits
    if weight < 50:
        fat_limit = 10
        category = "Underweight"
    elif 50 <= weight <= 70:
        fat_limit = 8
        category = "Normal weight"
    else:
        fat_limit = 6
        category = "Overweight"

    st.write(f"\nUser Weight: {weight} kg ({category})")

    if row[FAT] > fat_limit:
        st.error(f"{food} ❌ NOT recommended for Cholesterol")
    else:
        st.success(f"{food} ✅ recommended for Cholesterol")

    show_nutrition(row)

    # Content-based
    st.write("\nContent-Based Recommendations:")
    content_rec = users[users[FAT] <= fat_limit][FOOD]
    st.write("\n".join(content_rec.astype(str)))

    # Collaborative
    st.write("\nCollaborative Recommendations (Similar Users who preferred those food items):")
    collab = collaborative_recommendation(weight, "cholesterol", food)

    if len(collab) == 0:
        st.warning("No collaborative recommendations found.")
    else:
        for f in collab[:10]:
            st.write(".", f)

#------------------------------------------------------------------------------------------>
def healthy_food_checker(food, weight):

    row = users[users[FOOD].str.lower() == food.lower()]
    if row.empty:
        st.write("Food not found!")
        return
    row = row.iloc[0]

    # Weight limits
    if weight < 50:
        fat_limit, sugar_limit = 10, 8
        category = "Underweight"
    elif 50 <= weight <= 70:
        fat_limit, sugar_limit = 8, 6
        category = "Normal weight"
    else:
        fat_limit, sugar_limit = 6, 5
        category = "Overweight"

    st.write(f"\nUser Weight: {weight} kg ({category})")

    if row[FAT] <= fat_limit and row[SUGAR] <= sugar_limit:
        st.success(f"{food} ✅ is a Healthy Food")
    else:
        st.error(f"{food} ❌ is NOT a Healthy Food")

    show_nutrition(row)

    # Content-based
    st.write("\nContent-Based Recommendations:")
    content_rec = users[
        (users[FAT] <= fat_limit) &
        (users[SUGAR] <= sugar_limit)
    ][FOOD]
    st.write("\n".join(content_rec.astype(str)))

    # Collaborative
    st.write("\nCollaborative Recommendations (Similar Users who preferred those food items):")
    collab = collaborative_recommendation(weight, "healthy", food)

    if len(collab) == 0:
        st.warning("No collaborative recommendations found.")
    else:
        for f in collab[:10]:
            st.write(".", f)


