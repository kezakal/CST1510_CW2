# CST1510_CW2
week 8 - 12 lab submissions
# <Your app name>

<Two sentences: what your app does and who it is for.>

**Data:** <where it comes from, with the link>

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).


# COVID-19 Data Dashboard


This application is a Python-based COVID-19 data dashboard. The application retrieves COVID-19 data from a public API, processes it using Pandas, stores it in an SQLite database and shows the information through an interactive Streamlit dashboard.

The aim of the application is to make COVID-19 statistics easier to access, explore and analyse.
The application is designed to provide the following functionality:

- Retrieve COVID-19 data from a public API.
- Process and organise data using Pandas.
- Store records in an SQLite database.
- Allow users to register and log in.
- Search and filter database records.
- Create, read, update and delete records (CRUD).
- Display COVID-19 statistics through an interactive dashboard.
- Present data using tables, metrics and visualisations.

Remove any features that are not yet implemented.

## Data Source

The application retrieves data from the disease.sh COVID-19 API.

API endpoint:

https://disease.sh/v3/covid-19/countries?sort=cases

The dataset contains country-level COVID-19 statistics, including confirmed cases, deaths, recoveries and population information.

The retrieved data is converted into a Pandas DataFrame and stored locally in a CSV file before being imported into the SQLite database.

## Technologies Used

Technology | Purpose 

Python | Main programming language 
Pandas | Data processing and analysis 
Requests | Retrieving data from the API 
SQLite | Storing application data 
Streamlit | Interactive web application 
Git | Version control 
GitHub | Remote repository 
bcrypt | Password hashing

## Project Structure

```text
CST1510_CW2/
│
├── DATA/
│   ├── raw.csv
│   └── app.db
│
├── app_model/
|   ├── pycahce__
│   ├── __init__.py
|   ├── ai.py
|.  ├── session.py
│   ├── db.py
│   ├── schema.py
│   ├── users.py
│   └── records.py
│
├── fetch_data.py
├── load_data.py
├── main.py
├── readme.md
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

The project follows a modular structure to separate the data retrieval, the database management, authentication and the user interface.


## Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/kezakal/CST1510_CW2.git
```

### Step 2: Navigate to the project directory

```bash
cd CST1510_CW2
```

### Step 3: Create a virtual environment

```bash
python3 -m venv .venv
```

### Step 4: Activate the virtual environment


```bash
source .venv/bin/activate
```

### Step 5: Install the required libraries

```bash
pip install -r requirements.txt
```

##  Running the Application

### Step 1: Retrieve the COVID-19 data

```bash
python fetch_data.py
```

This retrieves the data from the API and creates the `raw.csv` file inside the DATA directory.

### Step 2: Initialise the database

```bash
python load_data.py
```

This creates the required database tables and imports the COVID-19 records.

### Step 3: Launch the Streamlit application

```bash
streamlit run app.py
```

The application will open in a web browser, normally at:

http://localhost:8501

Adjust these commands if your final application uses different filenames.

## 8. Database Design

The application uses an SQLite database called `app.db`.

The database is intended to contain two main tables:

### Users table

Stores user authentication information, including:

- User ID
- Username
- Password hash
- User role

### Records table

Stores the COVID-19 dataset imported from the CSV file.

The application supports CRUD operations, allowing authorised users to create, retrieve, update and delete records.

## Security

The application uses security measures to protect user information and database operations.

These include:

- Password hashing instead of storing plain-text passwords.
- Parameterised SQL queries to reduce the risk of SQL injection.
- Validation of database column names.
- Excluding the local database from GitHub using `.gitignore`.

Do not upload real user passwords, API keys or other sensitive information to the repository.

## Deployment

The application is intended to be deployed using Streamlit Community Cloud.

Public application URL: [Add your deployed application link here]

## Future Improvements

Possible future improvements include:

- Automatically refreshing the COVID-19 dataset.
- Comparing statistics between multiple countries.
- Adding more interactive charts.
- Improving mobile responsiveness.
- Providing more detailed data analysis.

## 

Developed as part of CST1510 Coursework 2.

Thembitsani keza sampa kalungu M01096129

| File | Job |

| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | the code: database, users, data, login state, AI |
