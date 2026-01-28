# What I Built
A REST API that serves Nigerian government MDA (Ministry) data with calculated statistics.

## Available Routes & Expected outputs

## 1. Home page
-**Route:** `GET /` 
- **Expected output:** ```text "Welcome to MDA payroll API"```

## 2. Test JSON
-**Route:** `GET /api/test`
- **Expected output:** ```json  {
        "message":"This is JSON data",
        "status":"success",
        "day": 2
    }
    ```
## 3. Education MDA Data 
-**Route** `GET /api/mda/education`
-**Expected output:** ```json {
    "mda_name":"Federal Ministry of Education",
    "employees":[
        #employee_1
        {"employee_id":"FME-001",
         "full_name":"Dr. Adebayo Ogunleso",
         "grade_level":"16","monthly_salary":750000,
         "job_title":"Director Of Tertiary Education",
         "Department":"Tertiary Education"},
      ...
    ]
}
```
## 4. Education Statistics
-**Route** `GET /api/stats/education` 
-**Expected output:** ```json {
    "average_salary":456000.0,
    "highest_paid": {
        "name":"Dr. Adebayo Ogunleso",
        "salary": 750000,
        },
        "mda_name": "Federal Ministry of Education",
        "total_employees":5
}
```
## 5. Dynamic Route(Success)
-**Route**`GET /api/mda/<mda_name>` 
-**Expected output:** ```text "Return the Education data (same as above)"```

## 6. Dynamic Route(Error Handling)
-**Route**`GET /api/mda/<mda_name>`
-**Expected output:** ```json {
    "error":"MDA not found",
    "requested":"mda_name"
}
```

## How to Run
```bash pip install flask
python app.py
```