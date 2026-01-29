from flask import Flask, jsonify
import json

app = Flask(__name__)

# ENTERPRISE DATA LOADER 
# load data into a global variable so we don't have to read the file 
# every time a user requests a page. This is good for performance.
DATA_FILE = 'data.json'
mda_data = {}

def load_data():
    """Loads the JSON data into memory securely."""
    global mda_data
    try:
        with open(DATA_FILE, 'r') as file:
            mda_data = json.load(file)
            print("SYSTEM: Data loaded successfully from data.json")
    except FileNotFoundError:
        print("CRITICAL: data.json not found. Creating empty registry.")
        mda_data = {"mdas": {}}
    except json.JSONDecodeError:
        print("CRITICAL: JSON file is corrupted.")
        mda_data = {"mdas": {}}

# Load data immediately when app starts
load_data()

# ROUTES 

@app.route('/')
def home():
    return jsonify({
        "message": "Federal Civil Service API is Online",
        "endpoints": [
            "/api/mdas",
            "/api/mda/<mda_name>",
            "/api/stats/<mda_name>",
            "/api/search/grade/<level>"
        ]
    })

# Route 1: List all MDAs
@app.route('/api/mdas')
def list_mdas():
    # We get the keys (education, health, finance)
    available_mdas = list(mda_data.get("mdas", {}).keys())
    return jsonify({
        "status": "success",
        "count": len(available_mdas),
        "mdas": available_mdas
    })

# Route 2: Get Specific MDA Data
@app.route('/api/mda/<mda_name>')
def get_mda(mda_name):
    mda_name = mda_name.lower()
    mdas = mda_data.get("mdas", {})
    
    if mda_name in mdas:
        return jsonify({
            "status": "success",
            "data": mdas[mda_name]
        })
    else:
        return jsonify({
            "status": "error",
            "message": f"MDA '{mda_name}' not found in registry."
        }), 404

# Route 3: Get Statistics (Analytics)
@app.route('/api/stats/<mda_name>')
def get_stats(mda_name):
    mda_name = mda_name.lower()
    mdas = mda_data.get("mdas", {})
    
    if mda_name not in mdas:
        return jsonify({"error": "MDA not found"}), 404
        
    employees = mdas[mda_name]['employees']
    total_staff = len(employees)
    
    # Calculate Stats
    total_salary = sum(emp['salary'] for emp in employees)
    avg_salary = total_salary / total_staff if total_staff > 0 else 0
    
    # Find Highest Paid (Python Max Function with key)
    highest_paid = max(employees, key=lambda x: x['salary'])
    
    return jsonify({
        "mda": mdas[mda_name]['mda_name'],
        "analytics": {
            "total_staff": total_staff,
            "total_monthly_wage_bill": f"₦{total_salary:,.2f}",
            "average_salary": f"₦{avg_salary:,.2f}",
            "highest_earner": {
                "name": highest_paid['name'],
                "salary": f"₦{highest_paid['salary']:,.2f}",
                "role": highest_paid['position']
            }
        }
    })

# Route 4: Global Search by Grade Level (Cross-Ministry)
@app.route('/api/search/grade/<grade_level>')
def search_by_grade(grade_level):
    results = []
    
    # Loop through EVERY Ministry
    for mda_key, mda_info in mda_data.get("mdas", {}).items():
        for emp in mda_info['employees']:
            if emp['grade_level'] == grade_level:
                # Add context so we know which ministry they belong to
                emp_copy = emp.copy()
                emp_copy['ministry'] = mda_info['mda_name']
                results.append(emp_copy)
                
    if not results:
        return jsonify({"message": f"No employees found on Grade Level {grade_level}"}), 404
        
    return jsonify({
        "search_criteria": f"Grade Level {grade_level}",
        "count": len(results),
        "results": results
    })

if __name__ == '__main__':
    app.run(debug=True)
