# # Staff Work Experience Calculator

#  📌 Description

# Staff Work Experience Calculator is a simple Python-based project that calculates the total work experience of a staff member.

# The user only needs to enter the employee's **joining date**. The program automatically takes the **current date** and calculates the total duration of employment in **Years, Months, and Days**.

# This project is useful for understanding how date and time calculations can be implemented in Python.


#  ✨ Features

# * Accepts the employee's joining date as input.
# * Automatically obtains the current date.
# * Calculates the employee's work duration.
# * Displays the result in:

#   * Years
#   * Months
#   * Days
# * Simple and easy-to-use program.
# * Uses Python's built-in `datetime` module.
# * No external libraries are required.

# 🎯 Uses

# This project can be used for:

# * HR departments
# * Employee record management
# * Staff service-duration tracking
# * Company administration
# * Employee experience tracking
# * Checking the completed service period of employees

# ## ⭐ Advantages

# 1. **Easy to Use** – Only the employee's joining date is required.
# 2. **Automatic Calculation** – The current date is automatically obtained by the program.
# 3. **Time Saving** – There is no need to calculate the duration manually.
# 4. **Accurate Calculation** – Python's `datetime` module helps handle different month lengths and leap years.
# 5. **Useful for HR** – Helps determine how long an employee has been working in the organization.
# 6. **Beginner-Friendly** – This is a simple project for learning Python date and time operations.
# 7. **No External Libraries** – The project uses only Python's built-in `datetime` module.

#  PROGRAM CODE

from datetime import date

joining_date = input("Enter Joining Date (DD-MM-YYYY): ")

d, m, y = map(int, joining_date.split("-"))
start_date = date(y, m, d)
today = date.today()

years = today.year - start_date.year
months = today.month - start_date.month
days = today.day - start_date.day

if days < 0:
    months -= 1

    if today.month == 1:
        prev_month = 12
        prev_year = today.year - 1
    else:
        prev_month = today.month - 1
        prev_year = today.year

    days += (date(today.year, today.month, 1) -
             date(prev_year, prev_month, 1)).days

if months < 0:
    years -= 1
    months += 12

print("Work Experience:", years, "Years,", months, "Months,", days, "Days")


# SAMPLE INPUT

# Enter Joining Date (DD-MM-YYYY): 10-06-2020

# OUTPUT

# Work Experience: 6 Years, 2 Months, 2 Days


#  🛠️ Technologies Used

# * **Python**
# * **datetime module**

# ## ▶️ How to Run

# ### 1. Clone the Repository

# ```bash
# git clone https://github.com/your-username/staff-work-experience-calculator.git
# ```

# ### 2. Open the Project Folder

# ```bash
# cd staff-work-experience-calculator
# ```

# ### 3. Run the Python Program

# ```bash
# python staff_experience.py
# ```

# ## 💻 Example

# ### Input

# ```text
# Enter Joining Date (DD-MM-YYYY): 10-06-2020
# ```

# ### Output

# ```text
# Work Experience: 6 Years, 2 Months, 1 Day
# ```

# ## 📂 Project Structure

# ```text
# staff-work-experience-calculator/
# │
# ├── staff_experience.py
# ├── README.md
# └── LICENSE
# ```

# ## 🔮 Future Improvements

# The project can be enhanced with the following features:

# * Add employee name and employee ID.
# * Calculate work experience for multiple employees.
# * Store employee information in a database.
# * Export employee records to Excel or CSV.
# * Create a graphical user interface (GUI).
# * Develop a web-based application.
# * Generate employee experience reports.
# * Add an option to calculate experience between two custom dates.

# ## 📚 Learning Outcomes

# By developing this project, beginners can learn:

# * Python `input()` function
# * Date and time handling
# * Python `datetime` module
# * Conditional statements
# * Basic calculations
# * User input validation
# * Creating and managing a simple GitHub project

# ## 📄 License

# This project is open-source and can be used for learning and educational purposes.
