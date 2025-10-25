# 🎬 Movie Data Pipeline Project

## ✅ Overview
This project demonstrates a basic **ETL (Extract, Transform, Load)** pipeline using Python, Pandas, and SQLite.

We extract movie and rating data from CSV files, clean & enrich the data, and load it into a structured relational database. Finally, we run SQL analytical queries to answer key business questions such as:
- Highest-rated movie
- Top 5 genres by rating
- Genres with most movies
- Average movie ratings per year

---

## 📂 Project Structure
movie_data_pipeline/
├── src/
│ ├── etl.py # ETL pipeline script
│ └── view_db.py # Runs SQL analysis and prints results
├── data/
│ ├── movies.csv
│ └── ratings.csv
├── db/
│ └── movies.db # Generated after running ETL
├── queries.sql # SQL analytical queries
├── schema.sql # Database schema structure
├── requirements.txt # Required Python packages
└── README.md

---

## ⚙️ ETL Pipeline Breakdown

### 🔹 Extract
Reads `movies.csv` and `ratings.csv` into Pandas DataFrames.

### 🔹 Transform
- Limits movie count for testing (`limit=200`)
- Cleans and splits movie genres into separate associations

### 🔹 Load
Creates 4 tables in SQLite:
- `movies`
- `genres`
- `ratings`
- `movie_genres` (many-to-many mapping)

---

## ▶️ How to Run the Project

### ✅ Step 1 — Create & Activate Virtual Environment
```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows
pip install -r requirement.txt
python -m src.etl
python src/view_db.py

📊 SQL Analytical Questions Answered

✅ 1️⃣ Highest rated movie
✅ 2️⃣ Top 5 genres by average rating
✅ 3️⃣ Genre with the most movies
✅ 4️⃣ Average movie rating by release year

➡️ Full queries available in sql/queries.sql

🧠 Design Choices
Topic	Decision
Data Model	Normalized relational schema
Genre Handling	Separated using a many-to-many table
Ratings	Stored in separate table linked with foreign keys
Flexibility	ETL parameterized to limit movie processing

This ensures data consistency, easy querying, and faster loading.

🚧 Challenges & How I Solved Them
Challenge	Solution
Genre data stored in a single column	Split values and normalized into lookup table
Foreign key constraints errors	Dropped tables securely before recreating
Ratings table missing column issues	Modified schema & ETL to match CSV
Git permission problems	Reset credentials and pushed under correct account

Every bug was fixed step-by-step to ensure a flawless pipeline ✅

✅ Final Output Example
1️⃣ Highest Rated Movie:
Awfully Big Adventure, An (1995) — ⭐ 5.0

2️⃣ Top Genres:
Documentary | Mystery | IMAX | War | Animation

3️⃣ Most Popular Genre:
Drama — 103 movies

4️⃣ Average Rating by Year:
1964 — 4.13
1967 — 3.88
...

📌 Summary

This project demonstrates practical Data Engineering skills:

✅ ETL Pipeline Development
✅ SQL Database Modeling
✅ Analytical Querying
✅ Version Control + Documentation