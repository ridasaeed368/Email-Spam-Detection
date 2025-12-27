import streamlit as st
import pandas as pd
import plotly.express as px

# --- Load dataset ---
data = pd.read_csv("EmailSpamDetectionUpdated.csv")
data.columns = ['ID', 'Offer', 'Link', 'Greeting', 'Known', 'Spam']

# --- Backend: Naive Bayes ---
P_spam = len(data[data['Spam']=='Yes']) / len(data)
P_notspam = len(data[data['Spam']=='No']) / len(data)

def compute_prob(feature, value, class_value):
    class_rows = data[data['Spam'] == class_value]
    return (len(class_rows[class_rows[feature] == value]) + 1) / (len(class_rows) + 2)

def predict_email(email):
    email = email.lower()
    has_offer = 'Yes' if 'offer' in email else 'No'
    has_link = 'Yes' if 'http' in email or 'www' in email else 'No'
    has_greet = 'Yes' if 'dear' in email or 'hello' in email else 'No'
    known_sender = 'Yes' if 'manager' in email or 'team' in email else 'No'

    P_yes = P_spam
    P_no = P_notspam

    P_yes *= compute_prob('Offer', has_offer, 'Yes')
    P_no *= compute_prob('Offer', has_offer, 'No')

    P_yes *= compute_prob('Link', has_link, 'Yes')
    P_no *= compute_prob('Link', has_link, 'No')

    P_yes *= compute_prob('Greeting', has_greet, 'Yes')
    P_no *= compute_prob('Greeting', has_greet, 'No')

    P_yes *= compute_prob('Known', known_sender, 'Yes')
    P_no *= compute_prob('Known', known_sender, 'No')

    total = P_yes + P_no
    P_yes_norm = P_yes / total
    P_no_norm = P_no / total

    prediction = "Spam" if P_yes_norm > P_no_norm else "Not Spam"
    return prediction, round(P_yes_norm,3), round(P_no_norm,3)

# --- Streamlit UI ---
st.set_page_config(page_title="💌 Email Detector", page_icon="🐱", layout="centered")

# --- Cute CSS with Lavender and Floating ribbons ---
st.markdown("""
<style>
.stApp {
    background: linear-gradient(120deg, #E6E6FA, #D8BFD8);
    font-family: 'Poppins', sans-serif;
    overflow: hidden;
}
.stButton>button {
    background: linear-gradient(to right, #FFB6C1, #FF69B4);
    color: white;
    font-size: 18px;
    border-radius: 15px;
    padding: 10px 25px;
    font-weight: bold;
}
h1, h2, h3, h4 {
    color: #800080;
}
/* Floating ribbons */
.ribbon {
  position: absolute;
  width: 50px;
  height: 10px;
  background-color: pink;
  animation: float 4s ease-in-out infinite;
  border-radius: 5px;
}
@keyframes float {
  0% {transform: translateY(0px);}
  50% {transform: translateY(-20px);}
  100% {transform: translateY(0px);}
}
</style>
""", unsafe_allow_html=True)

# Add floating ribbons
for i in range(5):
    st.markdown(f'<div class="ribbon" style="top:{i*15}%; left:{i*20}%"></div>', unsafe_allow_html=True)

st.title("💌 Email Detector 🐱")
st.subheader("Type your email and see live predictions instantly!")

# --- Real-time email input ---
email_text = st.text_area("✉ Enter Email Content", height=200)

if email_text.strip():
    pred, Pspam, Pnotspam = predict_email(email_text)

    # Plot probabilities using Plotly with pastel colors
    probs = pd.DataFrame({
        "Class": ["Spam", "Not Spam"],
        "Probability": [Pspam, Pnotspam]
    })
    fig = px.bar(probs, x='Class', y='Probability', text='Probability', range_y=[0,1],
                 color='Class', color_discrete_map={'Spam':'#FF69B4','Not Spam':'#BA55D3'})
    st.plotly_chart(fig, use_container_width=True)

    # Prediction output
    if pred == "Spam":
        st.error(f"🚨 Prediction: {pred}")
    else:
        st.success(f"✅ Prediction: {pred}")

    # Feature analysis
    st.markdown(f"""
    *Feature Analysis:*  
    - Contains 'offer': {'Yes' if 'offer' in email_text.lower() else 'No'}  
    - Contains link: {'Yes' if 'http' in email_text.lower() or 'www' in email_text.lower() else 'No'}  
    - Contains greeting: {'Yes' if 'dear' in email_text.lower() or 'hello' in email_text.lower() else 'No'}  
    - Known sender: {'Yes' if 'manager' in email_text.lower() or 'team' in email_text.lower() else 'No'}
    """)
else:
    st.info("⚠ Waiting for email text...")