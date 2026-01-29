# Federal Civil Service API (Flask Learning Journey)

## Project Overview
A scalable REST API designed to manage employee data across multiple Government Ministries (MDAs). This project demonstrates **Enterprise Data Architecture**, **JSON Persistence**, and **Dynamic Routing**.

**Current Status:** Day 3 Complete (Data Persistence & Analytics)

## Features (Day 3)
- **Multi-Tenant Architecture:** Supports distinct data for Education, Health, and Finance ministries.
- **Data Persistence:** Uses `data.json` for scalable data storage (simulating a NoSQL database).
- **Financial Analytics:** Automatically calculates Total Wage Bill, Average Salary, and Highest Earners per Ministry.
- **Cross-Ministry Search:** specific endpoints to filter employees by Grade Level across the entire government.
- **Error Handling:** Robust try/except blocks for file operations and invalid requests.

## Project Structure
### 1. General Info
- `GET /` : Health check and available endpoints.

### 2. Ministry Operations
- `GET /api/mdas` : List all registered Ministries.
- `GET /api/mda/<name>` : Retrieve full staff list for a specific Ministry (e.g., `education`, `finance`).

### 3. Analytics & Reporting
- `GET /api/stats/<name>` : View salary analytics and staff counts.
  - *Returns: Total Monthly Wage Bill, Average Salary, Highest Earner.*

### 4. Search
- `GET /api/search/grade/<level>` : Find all employees on a specific Grade Level (e.g., `10`, `16`) across ALL ministries.

## How to Run
1. Clone the repository.
2. Ensure `data.json` is present.
3. Run the server:
```bash
   python app_v2.py