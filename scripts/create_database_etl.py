# %% [markdown]
# # Day 3: Database Architecture & ETL Script
#
# **Objective:** Build a repeatable ETL (Extract, Transform, Load) script that:
# 1.  **Connects** to a SQL database.
# 2.  **Defines** a Star Schema using SQLAlchemy's Object-Relational Mapper (ORM).
# 3.  **Extracts** data from our cleaned CSV file.
# 4.  **Transforms** the data by splitting it into dimension and fact tables.
# 5.  **Loads** the transformed data into the newly created database schema.
#
# This single script handles both automated schema creation and the full ETL process.

# %%
# 1. Setup - Importing libraries
import pandas as pd
import ast
from sqlalchemy import create_engine, Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import sessionmaker, relationship, declarative_base
from sqlalchemy.exc import IntegrityError

# import os # No longer needed for MySQL

print("Libraries imported successfully.")

# %% [markdown]
# ---
# ## 2. Database and Schema Definition (SQLAlchemy ORM)
# We define our Star Schema as Python classes. SQLAlchemy will translate these classes into SQL tables.
# This script is now configured to use a MySQL database.

# %%
# --- MySQL Configuration ---
# IMPORTANT:
# 1. Make sure you have a MySQL driver installed:
#    pip install mysql-connector-python
# 2. Create a database in your MySQL server *before* running this script.
#    Example SQL command: CREATE DATABASE video_games;
# 3. Fill in your MySQL connection details below.

DB_USER = "root"
DB_PASSWORD = "admin"
DB_HOST = "127.0.0.1:8080"  # Or your MySQL server IP/hostname
DB_NAME = "video_games"  # The database you created in step 2
# Construct the database URL for MySQL
DATABASE_URL = f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

# Create a database engine
engine = create_engine(DATABASE_URL, echo=False)

# Base class for our declarative models
Base = declarative_base()

# Define the association table for the many-to-many relationship between games and genres
game_genre_association = pd.DataFrame()  # Placeholder for now


class DimGame(Base):
    __tablename__ = 'dim_game'
    game_id = Column(Integer, primary_key=True)
    title = Column(String(255), unique=True, nullable=False)
    release_date = Column(Date)
    genres = relationship("DimGenre", secondary="game_genre_association", back_populates="games")


class DimPlatform(Base):
    __tablename__ = 'dim_platform'
    platform_id = Column(Integer, primary_key=True)
    platform_name = Column(String(50), unique=True, nullable=False)


class DimPublisher(Base):
    __tablename__ = 'dim_publisher'
    publisher_id = Column(Integer, primary_key=True)
    publisher_name = Column(String(100), unique=True, nullable=False)


class DimGenre(Base):
    __tablename__ = 'dim_genre'
    genre_id = Column(Integer, primary_key=True)
    genre_name = Column(String(50), unique=True, nullable=False)
    games = relationship("DimGame", secondary="game_genre_association", back_populates="genres")


class GameGenreAssociation(Base):
    __tablename__ = 'game_genre_association'
    game_id = Column(Integer, ForeignKey('dim_game.game_id'), primary_key=True)
    genre_id = Column(Integer, ForeignKey('dim_genre.genre_id'), primary_key=True)


class FactSales(Base):
    __tablename__ = 'fact_sales'
    sale_id = Column(Integer, primary_key=True)
    game_id = Column(Integer, ForeignKey('dim_game.game_id'))
    platform_id = Column(Integer, ForeignKey('dim_platform.platform_id'))
    publisher_id = Column(Integer, ForeignKey('dim_publisher.publisher_id'))
    year = Column(Integer)
    rating = Column(Float)
    na_sales = Column(Float)
    eu_sales = Column(Float)
    jp_sales = Column(Float)
    other_sales = Column(Float)
    global_sales = Column(Float)
    plays = Column(Float)
    playing = Column(Float)
    backlogs = Column(Float)
    wishlist = Column(Float)
    num_reviews = Column(Float)
    times_listed = Column(Float)
    rank = Column(Integer)


# Drop all tables first to ensure a clean slate, then create them.
Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

print("Database schema and tables created successfully.")

# %% [markdown]
# ---
# ## 3. ETL Process
# Now we execute the Extract, Transform, and Load steps.

# %%
# --- EXTRACT ---
print("\n--- Starting ETL Process ---")
try:
    df = pd.read_csv(r'C:\Users\jaiku\PycharmProjects\video_game_analysis\data\processed\games_sales_and_engagement_cleaned.csv')
    # Convert date column to datetime objects
    df['release_date'] = pd.to_datetime(df['release_date'])
    # Safely parse string representations of lists
    df['genres'] = df['genres'].apply(lambda x: ast.literal_eval(x) if isinstance(x, str) else [])
    print("Step 1: Data extracted successfully from CSV.")
except FileNotFoundError:
    print("Error: 'games_sales_and_engagement_cleaned.csv' not found. Please run the Day 2 script first.")
    exit()

# --- TRANSFORM and LOAD ---
# We will populate the dimension tables first, then the fact table.

Session = sessionmaker(bind=engine)
session = Session()

try:
    # 2a. Populate Dimension Tables
    print("Step 2: Populating Dimension tables...")

    # DimPlatform
    platforms = [{'platform_name': p} for p in df['Platform'].unique()]
    session.bulk_insert_mappings(DimPlatform, platforms)

    # DimPublisher
    publishers = [{'publisher_name': p} for p in df['Publisher'].unique()]
    session.bulk_insert_mappings(DimPublisher, publishers)

    # DimGenre
    all_genres = set()
    df['genres'].dropna().apply(lambda genres: [all_genres.add(g) for g in genres])
    genres = [{'genre_name': g} for g in all_genres]
    session.bulk_insert_mappings(DimGenre, genres)

    # DimGame
    games = df[['title', 'release_date']].drop_duplicates(subset=['title']).to_dict(orient='records')
    session.bulk_insert_mappings(DimGame, games)

    session.commit()
    print("   - Dimensions Platform, Publisher, Genre, and Game populated.")

    # 2b. Create mapping dictionaries for faster lookups
    platform_map = {p.platform_name: p.platform_id for p in session.query(DimPlatform).all()}
    publisher_map = {p.publisher_name: p.publisher_id for p in session.query(DimPublisher).all()}
    genre_map = {g.genre_name: g.genre_id for g in session.query(DimGenre).all()}
    game_map = {g.title: g.game_id for g in session.query(DimGame).all()}

    # 2c. Populate Association Table
    # Create a de-duplicated dataframe of games and their genres
    game_genres_df = df[['title', 'genres']].drop_duplicates(subset=['title']).dropna(subset=['genres'])
    association_list = []
    for _, row in game_genres_df.iterrows():
        game_id = game_map.get(row['title'])
        if game_id:
            for genre_name in row['genres']:
                genre_id = genre_map.get(genre_name)
                if genre_id:
                    association_list.append({'game_id': game_id, 'genre_id': genre_id})

    session.bulk_insert_mappings(GameGenreAssociation, association_list)
    session.commit()
    print("   - Game-Genre association table populated.")

    # 3. Populate Fact Table
    print("Step 3: Populating FactSales table...")
    fact_sales_data = []
    for _, row in df.iterrows():
        fact_sales_data.append({
            'game_id': game_map.get(row['title']),
            'platform_id': platform_map.get(row['Platform']),
            'publisher_id': publisher_map.get(row['Publisher']),
            'year': row['Year'],
            'rating': row['rating'],
            'na_sales': row['na_sales'],
            'eu_sales': row['eu_sales'],
            'jp_sales': row['jp_sales'],
            'other_sales': row['other_sales'],
            'global_sales': row['global_sales'],
            'plays': row['plays'],
            'playing': row['playing'],
            'backlogs': row['backlogs'],
            'wishlist': row['wishlist'],
            'num_reviews': row['num_reviews'],
            'times_listed': row['times_listed'],
            'rank': row['Rank']
        })
    session.bulk_insert_mappings(FactSales, fact_sales_data)
    session.commit()
    print("   - FactSales table populated.")
    print("--- ETL Process Completed Successfully ---")

except Exception as e:
    session.rollback()
    print(f"An error occurred: {e}")
finally:
    session.close()

