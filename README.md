💌 Email Spam Detection App (Naive Bayes)

This project is an interactive Email Spam Detection web application built using Python and Streamlit. It applies the Naive Bayes classification algorithm to predict whether an email is Spam or Not Spam based on extracted textual features.

✨ Features

Real-time email spam prediction

Naive Bayes classification (backend logic)

Feature extraction from email text:

Presence of offers

Presence of links

Greetings

Known sender indicators

Probability visualization using Plotly

Interactive and cute UI with custom CSS styling

Fully browser-based Streamlit interface

🧠 Machine Learning Technique

Algorithm: Naive Bayes Classifier

Type: Supervised Learning

Smoothing: Laplace smoothing is applied to handle zero probabilities

🛠️ Technologies Used

Python

Streamlit

Pandas

Plotly

📂 Dataset

File: EmailSpamDetectionUpdated.csv

Columns Used:

Offer

Link

Greeting

Known

Spam (Target variable)

🚀 How to Run the Project
1️⃣ Clone the repository
git clone <your-repo-link>
cd <your-repo-folder>

2️⃣ Install dependencies
pip install streamlit pandas plotly

3️⃣ Run the Streamlit app
streamlit run app.py


(Rename the file if your script name is different.)

📊 Output

Displays Spam vs Not Spam probabilities

Shows prediction result with visual feedback

Provides feature-level analysis for transparency

🎓 Purpose

This project is designed for educational and learning purposes, demonstrating how a Naive Bayes classifier can be implemented from scratch and deployed using Streamlit for real-time predictions.

⚠️ Note

The model is rule-based feature-driven and does not use deep NLP embeddings.

Intended for academic demonstration and beginner-friendly understanding of spam classification.

👩‍💻 Author

Rida Saeed
