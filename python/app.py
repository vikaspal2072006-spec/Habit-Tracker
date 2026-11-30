
import streamlit as st
import json

# Load habits from JSON file
with open("python/data/habits.json", "r") as file:
    data = json.load(file)

saved_habits = data["habits"]

# Initialize session state
if "habits" not in st.session_state:
    st.session_state.habits = list(saved_habits.keys())

habits = st.session_state.habits

# Welcome section
st.title("🎯 Welcome to LifeOS")
st.subheader("Build better habits, build a better life.")

# User Profile
st.divider()
st.header("👤 User Profile")

name = st.text_input("Enter your name :- ")

if name:
    st.success(f"Welcome, {name}!!!")

# Display Habits
st.divider()
st.header("🎯 My Daily Habits")

for index, habit in enumerate(habits, start=1):
    st.write(index, habit)

# Add New Habit
st.divider()
st.subheader("➕ Add New Habit")

new_habit = st.text_input("Enter new habit")

if st.button("Add Habit"):

    new_habit = new_habit.strip()

    if not new_habit:
        st.warning("Please enter a habit name.")

    elif new_habit.lower() in [habit.lower() for habit in habits]:
        st.warning("Habit already exists!")

    else:
        habits.append(new_habit)
        data["habits"][new_habit] = False
        with open("python/data/habits.json", "w") as file:
            json.dump(data, file, indent=4)
            st.success("Habit added successfully!")
            st.rerun()

# Remove Habit
st.divider()
st.subheader("🗑️ Remove Habit")

if habits:
    selected_habit = st.selectbox(
        "Select a habit to remove",
        habits
    )
    if st.button("Remove Habit"):
        habits.remove(selected_habit)
        del data["habits"][selected_habit]
        with open("python/data/habits.json", "w") as file:
            json.dump(data, file, indent=4)
            st.success("Habit removed successfully!")
            st.rerun()
else:
    st.info("No habits available to remove.")

# Daily Habit Tracker
st.divider()
st.subheader("✅ Daily Habit Tracker")

habit_status = {}

for habit in habits:
    habit_status[habit] = st.checkbox(
        habit,
        value=data["habits"][habit]
    )

    if habit_status[habit] != data["habits"][habit]:
        data["habits"][habit] = habit_status[habit]

        with open("python/data/habits.json", "w") as file:
            json.dump(data, file, indent=4)

    if habit_status[habit]:
        st.success(f"{habit} completed")
    else:
        st.info(f"{habit} pending")

# Calculate Progress
complete_count = sum(habit_status.values())
total_habit = len(habits)

if total_habit > 0:
    percentage = (complete_count / total_habit) * 100
else:
    percentage = 0

# Display Progress
st.divider()
st.subheader("📊 Today's Progress")

st.metric("Completed Habits", f"{complete_count}/{total_habit}")
st.metric("Completion Rate", f"{percentage:.2f}%")

st.progress(percentage / 100)

st.write(f"**{percentage:.2f}% Completed**")
