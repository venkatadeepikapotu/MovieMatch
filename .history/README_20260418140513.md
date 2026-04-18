# 🎬 MovieMatch – Beginner-Friendly Movie Recommendation System

---

## 🚀 What is this project?

MovieMatch is a simple web application that suggests movies to users based on what they might like.

If you’ve ever seen:

* “Recommended for you” on Netflix
* “You might also like” on Amazon

👉 This project builds a **similar system from scratch using machine learning**.

---

## 🎯 Goal of the Project

The goal is to:

* Learn how recommendation systems work
* Build a real-world machine learning application
* Show how user data can be used to make predictions
* Create an interactive web app using Streamlit

---

## 🧠 Core Idea (Very Simple)

> If people similar to you liked a movie, you might like it too.

This concept is called **Collaborative Filtering**.

---

## 📊 Dataset Used

We use the **MovieLens dataset**, which contains:

* 👥 Users
* 🎬 Movies
* ⭐ Ratings given by users

Example:

| User | Movie    | Rating |
| ---- | -------- | ------ |
| 1    | Avengers | 4      |
| 1    | Batman   | 5      |
| 2    | Avengers | 3      |

👉 From this data, we try to predict:

> What will user 1 like next?

---

## 🔍 How the Recommendation System Works

Let’s break it into simple steps.

---

### Step 1: Load the data

We load:

* ratings (who rated what)
* movies (movie names and genres)

---

### Step 2: Train the model

We use an algorithm called **SVD (Singular Value Decomposition)**.

Don’t worry about the name — here’s the idea:

👉 Instead of remembering every rating,
the model learns hidden patterns like:

* which users like action movies
* which movies are similar

These hidden patterns are called **latent features**.

---

### Step 3: Predict ratings

For a given user:

* Find movies they haven’t watched
* Predict how much they would like each movie

---

### Step 4: Recommend movies

* Sort movies by predicted rating
* Return top recommendations

---

## 🔁 Full Flow (One Line)

> Train model → predict ratings → rank movies → recommend top-N

---

## 🧪 Model Evaluation

We check how good our model is using two metrics:

### 🔹 RMSE (Root Mean Squared Error)

* Measures prediction accuracy
* Penalizes large mistakes more

### 🔹 MAE (Mean Absolute Error)

* Measures average prediction error
* Easier to understand

### 📊 Results

* RMSE: **0.88**
* MAE: **0.67**

👉 Meaning:

* On average, predictions are off by ~0.67 rating points
* This is a **good baseline model**

---

## 🛠️ Tech Stack

### 💻 Backend / ML

* Python
* Pandas (data handling)
* NumPy
* Scikit-learn
* Surprise (recommendation algorithms)

### 🌐 Frontend

* Streamlit (for web app UI)

---

## 📂 Project Structure

```
MovieMatch/
│
├── app.py                # Web application (UI)
├── requirements.txt
├── README.md
├── .gitignore
│
└── src/
    ├── data_loader.py   # Downloads and loads dataset
    ├── recommender.py  # Model + recommendation logic
    └── evaluate.py     # Model evaluation
```

---

## ⚙️ How to Run the Project

### 1. Clone the repository

```
git clone https://github.com/<your-username>/MovieMatch.git
cd MovieMatch
```

---

### 2. Create a virtual environment

```
python -m venv .venv
```

Activate it:

**Windows (PowerShell):**

```
.venv\Scripts\Activate.ps1
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

### 4. Run model evaluation

```
python -m src.evaluate
```

---

### 5. Run the web app

```
streamlit run app.py
```

---

## 🖥️ How to Use the App

1. Select a **User ID**
2. Choose number of recommendations
3. Click **Get Recommendations**
4. View:

   * Recommended movies
   * Movies already rated

---

## 💡 Example

If a user likes:

* Action movies ⭐⭐⭐⭐⭐
* Comedy movies ⭐⭐⭐

The system learns this pattern and recommends:
👉 More action-heavy movies

---

## ⚡ Why This Project is Important

This project demonstrates:

* Machine Learning fundamentals
* Recommendation systems (used by Netflix, Amazon)
* Data processing with Pandas
* Model evaluation (RMSE, MAE)
* Full-stack integration (ML + UI)

---

## ⚠️ Limitations

* Doesn’t work well for new users (cold start problem)
* Doesn’t use movie content (genre, actors)
* Needs enough data to make good predictions

---

## 🔥 Future Improvements

* 🎞️ Add movie posters (better UI)
* 🔍 Search movies instead of user ID
* 🤝 Hybrid recommender (content + collaborative)
* ⚡ Faster predictions
* ☁️ Deploy online (Streamlit Cloud)

---

## 🙌 Acknowledgements

* MovieLens Dataset – GroupLens Research
* Surprise Library

---

## 📌 Final Note

This project is built to **understand how real-world recommendation systems work** in a simple and practical way.

---

## 📬 Contact

Feel free to connect or reach out if you have questions!

---
