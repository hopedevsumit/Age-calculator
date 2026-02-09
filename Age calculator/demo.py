from datetime import datetime

def calculate_age(birth_year, birth_month, birth_day):
    today = datetime.today()
    birth_date = datetime(birth_year, birth_month, birth_day)
    
    # Calculate age
    age_years = today.year - birth_date.year
    age_months = today.month - birth_date.month
    age_days = today.day - birth_date.day
    
    # Adjust for negative months/days
    if age_days < 0:
        age_months -= 1
        # Get days in previous month
        prev_month = (today.month - 1) if today.month > 1 else 12
        prev_year = today.year if today.month > 1 else today.year - 1
        days_in_prev_month = (datetime(prev_year, prev_month + 1, 1) - datetime(prev_year, prev_month, 1)).days
        age_days += days_in_prev_month
    
    if age_months < 0:
        age_years -= 1
        age_months += 12
    
    return age_years, age_months, age_days

def main():
    print("Age Calculator")
    try:
        birth_year = int(input("Enter your birth year (e.g., 1990): "))
        birth_month = int(input("Enter your birth month (1-12): "))
        birth_day = int(input("Enter your birth day (1-31): "))
        
        if not (1 <= birth_month <= 12) or not (1 <= birth_day <= 31):
            print("Invalid date! Please enter valid month (1-12) and day (1-31).")
            return
        
        years, months, days = calculate_age(birth_year, birth_month, birth_day)
        print(f"You are {years} years, {months} months, and {days} days old.")
    except ValueError:
        print("Invalid input! Please enter integers for year, month, and day.")

if __name__ == "__main__":
    main()