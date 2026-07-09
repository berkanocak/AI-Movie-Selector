# 🍿 AI Movie Selector

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![TMDB API](https://img.shields.io/badge/TMDB_API-01B4E4?style=for-the-badge&logo=themoviedatabase&logoColor=white)

**AI Movie Selector** is a smart, content-based recommendation engine built with Python and Streamlit. It leverages Natural Language Processing (NLP) techniques to understand the semantic relationship between movies and provides highly accurate recommendations. The UI is dynamically enriched with real-time movie posters and overviews fetched from The Movie Database (TMDb) API.

## ✨ Key Features

* **Content-Based AI Engine:** Uses `TfidfVectorizer` and `cosine_similarity` to analyze movie genres and titles, finding mathematical similarities between films.
* **Real-Time TMDb Integration:** Dynamically fetches high-quality movie posters, localized overviews, and external TMDb links for recommended movies.
* **Smart Filtering & Search:** Users can filter AI recommendations by release year ranges, specific genres, and the number of desired results (Top-K).
* **Advanced UI/UX:** Custom CSS injection (`ui_styles.py`) transforms the standard Streamlit layout into a modern, dark-themed, sleek web app with responsive movie cards, animated progress bars for similarity scores, and a hero banner.
* **High Performance (Caching):** The TF-IDF model and feature matrices are cached in memory using `@st.cache_resource`, ensuring that generating recommendations takes milliseconds without recalculating the NLP pipeline.
* **One-Click Startup:** Includes a customized `run_app.bat` script for Windows users that automatically creates a virtual environment, installs dependencies, and launches the app.

## 🧠 Under the Hood (How the AI Works)

1. **Data Preprocessing:** Raw CSV files are cleaned using Regular Expressions (RegEx) to extract release years and normalize titles (`data_prep_min.py`).
2. **Vectorization:** The cleaned text (titles + genres) is transformed into a mathematical matrix using **TF-IDF (Term Frequency-Inverse Document Frequency)**. This highlights unique attributes of a movie while ignoring common stop words.
3. **Similarity Calculation:** When a user searches for a movie, the engine calculates the **Cosine Similarity** between the searched movie's vector and all other 30,000+ movies in the dataset, returning the closest matches sorted by relevance.

## 🛠 Tech Stack

* **Frontend:** Streamlit, Custom CSS/HTML
* **Machine Learning / NLP:** `scikit-learn`
* **Data Manipulation:** `pandas`, `numpy`
* **External API:** TMDb (The Movie Database) via `requests`
* **Environment Management:** Windows Batch Scripting, `dotenv`

## 🚀 Getting Started

### Prerequisites
* Python 3.9+
* A TMDb API Read Access Token (v4 auth). You can get one for free at [developer.themoviedb.org](https://developer.themoviedb.org/).

### Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/yourusername/ai-movie-selector.git](https://github.com/yourusername/ai-movie-selector.git)
   cd ai-movie-selector

Build by Berkan Ocak.
