from flask import Flask, jsonify

app = Flask(__name__)

# Data from payroll dashboard week1-day1
mda_data = {
    "mda_name": "Federal Ministry of Education",
    "employees": [
        {"employee_id": "FME-001", "full_name": "Dr. Adebayo Ogunleso", "grade_level": "16", "monthly_salary": 750000, "job_title": "Director Of Tertiary Education", "Department": "Tertiary Education"},
        {"employee_id": "FME-002", "full_name": "Fatima Musa", "grade_level": "14", "monthly_salary": 485000, "job_title": "Assistant Director Finance and Account", "Department": "Tertiary Education"},
        {"employee_id": "FME-003", "full_name": "Mr. Chinedu Okafor", "grade_level": "12", "monthly_salary": 320000, "job_title": "Principal Education Officer", "Department": "Basic Education"},
        {"employee_id": "FME-004", "full_name": "Mrs. Grace Eke", "grade_level": "10", "monthly_salary": 215000, "job_title": "Senior Accountant", "Department": "Finance and Accounting"},
        {"employee_id": "FME-005", "full_name": "Usman Bello", "grade_level": "08", "monthly_salary": 135000, "job_title": "Education Officer", "Department": "Basic Education"}
    ]
}

# Helper Functions
def average_salary(mda):
    employees = mda["employees"]
    if len(employees) == 0:
        return 0
    total_salary = 0
    for employee in employees:
        total_salary += employee["monthly_salary"]
    # Calculate average AFTER the loop (More efficient)
    return total_salary / len(employees)

def highest_paid(mda):
    employees = mda["employees"]
    if not employees:
        return None
    
    highest_salary = 0
    highest_earner_name = ""
    
    for employee in employees:
        if employee["monthly_salary"] > highest_salary:
            highest_salary = employee["monthly_salary"]
            highest_earner_name = employee["full_name"]
            
    # FIXED: Return a Dictionary so it matches your README documentation
    return {
        "name": highest_earner_name,
        "salary": highest_salary
    }

def get_total_employees(mda):
    return len(mda["employees"])

# Routes
@app.route('/')
def home():
    return "Welcome to MDA payroll API"

@app.route('/api/test')
def test():
    data = {
        "message": "This is JSON data",
        "status": "success",
        "day": 2
    }
    return jsonify(data)
    
@app.route('/api/mda/education')
def get_education_mda():
    return jsonify(mda_data)

@app.route('/api/stats/education')
def get_education_stats():
    stats = {
        "mda_name": mda_data["mda_name"],
        "total_employees": get_total_employees(mda_data),
        "average_salary": average_salary(mda_data),
        "highest_paid": highest_paid(mda_data)
    }
    return jsonify(stats)

@app.route('/api/mda/<mda_name>')
def get_mda_dynamic(mda_name):
    search_name = mda_name.lower()
    if search_name == "education":
        return jsonify(mda_data)
    else:
        return jsonify({"error": "MDA not found", "requested": mda_name}), 404

if __name__ == '__main__':
    app.run(debug=True)