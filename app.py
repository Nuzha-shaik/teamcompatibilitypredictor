from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Read employee dataset
employees = pd.read_csv("employee_dataset.csv")


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/recommend', methods=['POST'])
def recommend():

    # Project Details
    project_name = request.form['project_name']
    department = request.form['department']

    # Required Skills
    python = int(request.form['python'])
    java = int(request.form['java'])
    sql = int(request.form['sql'])
    ml = int(request.form['ml'])
    communication = int(request.form['communication'])
    team_size = int(request.form['team_size'])

    # Copy dataset
    data = employees.copy()

    # Only available employees
    data = data[data['Availability'] == 'Yes']

    # Filter by department
    data = data[data['Department'] == department]

    # Calculate Suitability Score
    data['SuitabilityScore'] = (
        abs(data['Python'] - python) * 25 +
        abs(data['Java'] - java) * 15 +
        abs(data['SQL'] - sql) * 15 +
        abs(data['MachineLearning'] - ml) * 25 +
        abs(data['Communication'] - communication) * 10 +
        (10 - data['Experience']) * 5 +
        (10 - data['Leadership']) * 3 +
        (10 - data['ProblemSolving']) * 2
    )

    # Sort by score (lower is better)
    data = data.sort_values(by='SuitabilityScore')

    # Select only required columns
    recommended_team = data.head(team_size)[[
        "EmployeeID",
        "EmployeeName",
        "Department",
        "Experience",
        "Python",
        "Java",
        "MachineLearning",
        "SuitabilityScore"
    ]]

    # Overall Team Success
    team_success = round(100 - (recommended_team['SuitabilityScore'].mean() / 10), 2)

    return render_template(
        "result.html",
        table=recommended_team.to_html(classes='table table-striped', index=False),
        project_name=project_name,
        department=department,
        success=team_success
    )


if __name__ == "__main__":
    app.run(debug=True)