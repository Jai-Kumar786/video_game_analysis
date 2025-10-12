

# 🎮 Video Game Sales \& Engagement Analysis



*An end-to-end data engineering and business intelligence project transforming raw, disparate data into a strategic decision-making tool for the video game industry.*



## 📖 Project Description

This project provides a comprehensive analysis of the video game market by transforming raw, disparate datasets into a structured **data warehouse** and an **interactive business intelligence dashboard**. The primary objective is to uncover actionable insights into game popularity, market trends, and consumer behavior to support strategic decision-making for developers, marketers, and publishers.

The project began with a significant data engineering phase. Two separate datasets—one covering player engagement and another detailing global sales—were cleaned, processed, and intelligently merged using advanced **fuzzy string matching** in Python. This created a single, reliable source of truth. Following this, a robust, analytics-optimized data warehouse was designed using a **Star Schema** and built in **MySQL**. A repeatable ETL script was developed to populate this database, structuring the data for high-performance querying.

The final deliverable is a multi-page **Power BI report** connected directly to the data warehouse. This dashboard provides a dynamic interface for exploring the data, featuring an executive overview, deep dives into platform and genre performance, and competitive analysis of top publishers and games.

## 🎯 Project Objective

The goal is to deliver a unique, in-depth analysis of the video game market that goes beyond standard reporting. This project demonstrates a complete data engineering and business intelligence workflow, transforming raw, messy data into a polished and actionable strategic tool. The final Power BI dashboard serves as a comprehensive resource for answering key business questions and exploring market dynamics.

***

## ✨ Key Features

| Feature | Description | Technologies |
| :-- | :-- | :-- |
| **🔧 Advanced Data Integration** | Cleans, parses, and merges two disparate datasets (`games.csv`, `vgsales.csv`) using fuzzy string matching to create a unified view of the market. | `Python`, `Pandas`, `thefuzz` |
| **🗄️ SQL Data Warehouse** | Builds an analytics-optimized data warehouse in MySQL using a Star Schema architecture, populated by a repeatable Python ETL script. | `MySQL`, `SQLAlchemy`, `Python` |
| **📊 Interactive BI Dashboard** | A multi-page Power BI report with interactive visuals for deep-dive analysis into genres, platforms, publishers, and the relationship between sales and user engagement. | `Power BI`, `DAX` |
| **🧠 Comprehensive Analysis** | The project culminates in a detailed report answering **30 key business questions** based on the insights derived from the dashboard. | `Power BI`, `Data Analysis` |


***

## 🛠️ Tech Stack

- **Programming Languages:** `Python`, `SQL`, `DAX`
- **Data Manipulation \& Analysis:** `Pandas`
- **Database:** `MySQL`, `SQLAlchemy`
- **Business Intelligence:** `Microsoft Power BI`
- **String Matching:** `thefuzz`, `python-Levenshtein`

***

## ⚙️ Project Workflow

The project follows a systematic data engineering and business intelligence workflow:

```mermaid
graph TD
    A["<b style='font-size:16px'>Raw Data</b><br>games.csv & vgsales.csv"] --> B["<b style='font-size:16px'>Data Cleaning & Merging</b><br>Fuzzy Matching with Python/Pandas"];
    B --> C["<b style='font-size:16px'>Unified CSV</b><br>games_sales_and_engagement_cleaned.csv"];
    C --> D["<b style='font-size:16px'>ETL to Data Warehouse</b><br>Python script populates<br>MySQL Star Schema"];
    D --> E["<b style='font-size:16px'>MySQL Database</b><br>Fact & Dimension Tables"];
    E --> F["<b style='font-size:16px'>Power BI Dashboard</b><br>Interactive Visualizations<br>& Business Insights"];

    classDef data fill:#e0f7fa,stroke:#00acc1,stroke-width:2px;
    classDef process fill:#e8f5e9,stroke:#43a047,stroke-width:2px;
    classDef db fill:#f3e5f5,stroke:#8e24aa,stroke-width:2px;
    classDef bi fill:#fff3e0,stroke:#fb8c00,stroke-width:2px;

    class A,C data;
    class B,D process;
    class E db;
    class F bi;
```


***

## 🚀 Setup and Installation

Follow these steps to set up the project environment locally.

### 1. Clone the Repository:

```bash
git clone <your-repository-url>
cd <your-repository-name>
```


### 2. Create a Python Environment:

It is highly recommended to use a virtual environment.

**Using conda:**

```bash
conda create -n video_game_analysis python=3.9
conda activate video_game_analysis
```

**Or using venv:**

```bash
python -m venv venv
# On Windows: venv\Scripts\activate
# On macOS/Linux: source venv/bin/activate
```


### 3. Install Dependencies:

Create a `requirements.txt` file with the following content and then install it.

**`requirements.txt`**

```
pandas
sqlalchemy
mysql-connector-python
thefuzz
python-Levenshtein
```

**Installation command:**

```bash
pip install -r requirements.txt
```


### 4. Set up MySQL Database:

- Ensure you have a MySQL server running.
- Create a new database for the project using a SQL client or the command line:

```sql
CREATE DATABASE video_games;
```

- **Important:** Update the database credentials in the `scripts/create_database_etl.py` script with your username, password, host, and database name.

***

## ▶️ How to Run the Project

Execute the scripts in the following order:

### 1. Run the Data Cleaning Script:

This will process the raw data and generate the unified `games_sales_and_engagement_cleaned.csv` file in the appropriate directory.

```bash
python scripts/day_2_advanced_cleaning.py
```


### 2. Run the ETL Script:

This will populate your MySQL database with the cleaned and structured data, creating the tables defined in the Star Schema.

```bash
python scripts/create_database_etl.py
```


### 3. Open the Power BI Report:

- Open the `.pbix` file included in the repository.
- If prompted, refresh the data source and ensure it connects to your local MySQL database.
- You can now interact with the dashboard and explore the insights.

