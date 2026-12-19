# Restaurant Business Analysis

## Project Overview
Restaurant Business Analysis is a data analytics project based on Zomato Bangalore restaurant data. It studies restaurant ratings, customer reviews, pricing, cuisines and online ordering patterns.

## Objectives
- Analyze restaurant ratings and customer reviews.
- Study restaurant pricing and popular cuisines.
- Identify popular restaurant locations.
- Understand online ordering patterns.
- Present findings through an interactive dashboard.

## Dataset
- Source: Kaggle – Zomato Bangalore Restaurants
- Original records: 51,717
- Cleaned records: 51,672
- Final columns: 19

## Technologies Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- SQLite
- Flask and Flask-CORS
- HTML, CSS and JavaScript

## Data Preprocessing
- Handled missing values.
- Checked duplicate records.
- Converted rating and cost columns into numeric values.
- Standardized inconsistent text values.
- Encoded online ordering and table booking columns.
- Identified outliers using the IQR method.

## Exploratory Data Analysis
The project analyzes:
- Restaurant rating distribution.
- Popular cuisines.
- Average cost by cuisine.
- Relationship between ratings and cost.
- Online ordering versus ratings.
- Customer review sentiment based on review ratings.

## Database
The cleaned restaurant data is stored in SQLite. SQL queries are used to analyze restaurant ratings, locations, cuisines, votes, ordering options and pricing.

## Backend
A Flask backend connects to SQLite and provides REST API endpoints for project summary, restaurant search, locations and customer sentiment.

## Frontend
The web dashboard displays:
- Project summary cards.
- Six data visualizations.
- Customer sentiment information.
- Restaurant search and records.
- Key project insights.

## Key Findings
- 51,672 restaurant records were retained after cleaning.
- Average restaurant rating is 3.70 out of 5.
- Average cost for two people is approximately ₹555.50.
- North Indian cuisine has the highest number of cuisine listings.
- Approximately 58.9% of restaurants support online ordering.
- Approximately 63.16% of analyzed reviews are positive based on their ratings.

## How to Run the Project

1. Install Python.
2. Install the required packages:

   `pip install -r requirements.txt`

3. Run the Flask application:

   `python backend/app.py`

4. Open the dashboard:

   `http://127.0.0.1:5000/`

## Project Structure

- dataset – cleaned dataset
- preprocessing – data preprocessing code
- analysis – exploratory data analysis code
- visualizations – generated charts
- database – SQLite database and SQL queries
- backend – Flask application
- frontend – HTML, CSS and JavaScript
- slides – project presentation

## Conclusion
This project provides insights into Bangalore's restaurant business using data preprocessing, exploratory analysis, SQL queries and an interactive web dashboard.