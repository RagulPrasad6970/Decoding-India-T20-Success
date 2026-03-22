# 🏏 Why India Dominates T20 Cricket (2024–2026): A Data-Driven Analysis

## 📌 Project Overview

This project performs a **ball-by-ball analysis of India's T20 matches (2024–2026)** to uncover the key patterns behind India's success in modern T20 cricket.

Instead of simple statistics, this project focuses on:

* Match phase dominance
* Batting and bowling efficiency
* Pressure creation
* Player-level impact

---

## 🎯 Objective

To answer the core question:

> **What key performance patterns explain India's success in T20 cricket?**

---

## 📂 Dataset Description

The dataset is built from **raw JSON match files** and converted into a structured format.


## 💡 What This Project Demonstrates

- Data cleaning and preprocessing from raw JSON
- Feature engineering for sports analytics
- Exploratory Data Analysis (EDA)
- Data storytelling and insight generation
- Real-world problem framing


### 🔹 Features Included

* Match-level data: venue, date, teams, winner, toss
* Ball-level data: batter, bowler, runs, wickets
* Advanced features:

  * Ball number
  * Match phase (Powerplay, Middle, Death)
  * Boundary indicators (4s, 6s)
  * Extras breakdown (wide, no-ball, leg-bye, bye)
  * Pressure index (dot balls + wickets)

---

## ⚙️ Data Pipeline

### Step 1: JSON Extraction

* Parsed multiple folders (2024, 2025, 2026)
* Filtered only T20 matches
* Extracted ball-by-ball data

### Step 2: Feature Engineering

Created new columns:

* `phase` → Powerplay / Middle / Death
* `is_dot` → dot ball indicator
* `is_boundary` → boundary detection
* `pressure` → dot + wicket

### Step 3: Data Integration

* Extracted `date` separately from JSON
* Merged using `match_id`

---

## 📊 Key Analyses

### 🟢 Batting Analysis

* Strike rate trends
* Boundary contribution
* Phase-wise scoring

### 🔵 Bowling Analysis

* Economy rate
* Dot ball percentage
* Wicket distribution

### ⚡ Match Phase Analysis

* Powerplay dominance
* Middle-over stability
* Death-over acceleration

### 🧠 Pressure Analysis

* Dot ball clusters
* Wicket bursts
* Pressure vs match outcome

---
## ❓ Why not Gill?

While Shubman Gill is a technically sound batter, data suggests that he may not be the most optimal fit for an aggressive T20 opening role compared to his peers.

---

### ⚡ Phase-wise Strike Rate Comparison

![Phase Strike Rate](plots/7.png)

🔍 **Insights:**
- Gill has relatively lower strike rates in **Powerplay and Middle overs**
- Other players like Abhishek Sharma and Ishan Kishan show more aggressive intent
- In modern T20 cricket, faster starts are crucial for team success

---

### 🧬 Player DNA Analysis

![Player DNA](plots/9.png)

🔍 **Insights:**
- Gill shows:
  - Lower **Boundary %**
  - Moderate **Strike Rate**
- Compared to others, he lacks **explosiveness**
- Players like:
  - Abhishek Sharma → aggressive powerplay hitter  
  - Ishan Kishan → high boundary + strike rate  

---

### 📌 Conclusion

While Gill provides stability, India's T20 strategy prioritizes:
- High strike rate
- Boundary hitting
- Powerplay dominance

👉 Hence, more aggressive openers are often preferred over Gill in T20 formats.

## 🔍 Key Insights

* India builds strong **powerplay foundations**
* Maintains **middle-over stability**
* Accelerates effectively in **death overs**
* Bowlers create sustained **pressure via dot balls**
* Key players consistently deliver in crucial phases

---

## ⭐ Player Spotlight

### 🔥 Abhishek Sharma

* Aggressive top-order batter
* High strike rate in powerplay
* Provides explosive starts

### 🎯 Varun Chakravarthy

* Mystery spinner controlling middle overs
* High dot ball percentage
* Breaks partnerships

### 💥 Jasprit Bumrah

* Elite death-over specialist
* Exceptional economy under pressure
* Key wicket-taker in crucial moments

---

## 📈 Tools & Technologies

* Python 
* Pandas
* NumPy
* Matplotlib / Plotly
* JSON Processing

---

## ⚠️ Limitations

* Dataset includes only India matches
* No direct comparison with other teams
* Some features approximated (boundary detection)

---

## 🚀 Future Work

* Add opponent datasets for comparison
* Build win prediction models
* Create player interaction networks (Graph ML)
* Deploy dashboard using Streamlit

---

## 📌 Conclusion

India’s success in T20 cricket is not random — it is driven by:

* Structured phase-wise strategy
* Balanced batting and bowling
* Consistent player performances
* Strong pressure-building ability

---
## ⚙️ How to Run 

```bash
pip install pandas numpy matplotlib plotly tqdm
python convert.py
Run analysis.ipynb for EDA and visualizations

convert.py is used to extract ball-by-ball data from raw JSON files, and analysis.ipynb is used for analysis and insights.
## 👨‍💻 Author

**Ragul Prasad**  
Data Science Student  

[![LinkedIn](https://img.shields.io/badge/LinkedIn-blue?logo=linkedin)](https://www.linkedin.com/in/ragul-prasad-0305m1209)
[![GitHub](https://img.shields.io/badge/GitHub-black?logo=github)](https://github.com/RagulPrasad6970)