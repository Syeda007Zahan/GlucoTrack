GlucoTrack

Blood Glucose Monitoring and Analysis System

GlucoTrack is a Python-based application developed to record, store, visualize, and review blood glucose readings.



The application provides a simple interface where users can enter glucose readings, calculate their average, view changes over time, and review their previous records.



Main Features

Add new glucose readings.

Save readings using CSV file storage.

Calculate the average glucose reading.

Visualize glucose trends using a graph.

View previous readings in a history table.

Display information about the application.





Technologies Used

The project is developed using the following technologies:



Python: Main programming language.

Streamlit: Creates the graphical user interface.

Pandas: Organizes and handles reading data.

Matplotlib: Creates glucose trend visualizations.

CSV: Stores glucose readings.

Git: Tracks code changes and project development.





\### Installation and Setup



To run GlucoTrack on a Windows computer:



1\. Install Python.

2\. Open PowerShell in the project folder.

3\. Create a virtual environment:



&#x20;  `python -m venv .venv`



4\. Activate the virtual environment:



&#x20;  `.\\.venv\\Scripts\\Activate.ps1`



5\. Install the required libraries:



&#x20;  `python -m pip install -r requirements.txt`



6\. Start the application:



&#x20;  `python -m streamlit run app.py`





\### How to Use



1\. Start the application using the command shown above.

2\. Enter a blood glucose reading in the input field.

3\. Click the \*\*Add Reading\*\* button to save it.

4\. View the average reading on the dashboard.

5\. Check the glucose trend graph to see changes over time.

6\. Review previously saved readings in the Reading History table.



New readings are stored in `glucose\_readings.csv` so they can be loaded again when the application is restarted.





\### Project Structure



```text

GlucoTrack/

│

├── app.py                  # Main Streamlit application

├── main.py                 # Original command-line version

├── glucose\_readings.csv    # Stored glucose readings

├── cat\_glucotrack.png      # Application mascot image

├── requirements.txt        # Required Python libraries

├── README.md               # Project documentation

└── .gitignore              # Files excluded from Git





How the Application Works
The application is mainly managed through app.py, which creates the Streamlit interface and connects the different features.

Streamlit displays the Dashboard and About pages and handles user interactions.
When a user enters a glucose reading, the application adds it to the reading list.
The save_readings() function stores the readings in glucose_readings.csv.
The load_readings() function loads previously saved readings when the application starts.
Pandas organizes the reading data for the history table.
Matplotlib creates the glucose trend graph.
The average reading is calculated using Python.
These components work together to allow users to enter, save, calculate, and visualize glucose readings.


## Installation and Setup

1. Install Python on your computer.
2. Open PowerShell in the GlucoTrack project folder.
3. Create a virtual environment:

   `python -m venv .venv`

4. Activate the virtual environment:

   `.\.venv\Scripts\Activate.ps1`

5. Install the required libraries:

   `python -m pip install -r requirements.txt`

6. Start the application:

   `python -m streamlit run app.py`



## How to Use

1. Launch the application using Streamlit.
2. Open the application in your web browser.
3. Enter a glucose reading in the input field.
4. Click the **Add Reading** button to save it.
5. View the average glucose reading on the dashboard.
6. Check the glucose trend graph to see changes over time.
7. Review previous readings in the Reading History table.
8. Select **About** in the navigation section to learn about the application.

All readings are stored in the `glucose_readings.csv` file.



## Purpose and Limitations

GlucoTrack is designed for personal glucose recordkeeping and educational purposes.

The application helps users store readings, calculate averages, and visualize glucose trends.

It does not provide medical diagnosis, treatment recommendations, or professional medical advice.

The application does not connect to a medical device or use a trained AI model.