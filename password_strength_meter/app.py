import streamlit as st
import re

# Page config
st.set_page_config(page_title="Password Strength Checker", page_icon="🔐")

# Title and intro
st.title("🔐 Password Strength Checker")
st.markdown("""
## Welcome to the ultimate password strength checker! 👋  
Use this simple tool to check the strength of your password and get suggestions on how to make it stronger.  
We will give you helpful tips to create a **Strong Password** 🔐
""")

# Input
password = st.text_input("Enter Your Password", type="password")
feedback = []
score = 0

# Check password when input is entered
if password:
    # Length check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("❌ Password should be at least 8 characters long.")

    # Uppercase and lowercase check
    if re.search(r'[A-Z]', password) and re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("❌ Password should contain both uppercase and lowercase characters.")

    # Digit check
    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("❌ Password should contain at least one digit.")

    # Special character check
    if re.search(r'[!@#$%^&*]', password):
        score += 1
    else:
        feedback.append("❌ Password should contain at least one special character (!@#$%^&*).")

    # Final feedback based on score
    if score == 4:
        feedback.append("✅ Your password is strong! 🎉")
    elif score == 3:
        feedback.append("🟡 Your password is medium strength. It could be stronger.")
    else:
        feedback.append("🔴 Your password is weak. Please make it stronger.")

    # Show feedback
    st.markdown("## 💡 Improvement Suggestions")
    for tip in feedback:
        st.write(tip)

else:
    st.info("Please enter your password to get started.")
