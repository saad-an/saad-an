import calendar
import re
from datetime import datetime
from zoneinfo import ZoneInfo

def calculate_age_ymd(birth_year, birth_month, birth_day):
    today = datetime.now(ZoneInfo("Asia/Kolkata")).date()
    
    years = today.year - birth_year
    months = today.month - birth_month
    days = today.day - birth_day
    
    if days < 0:
        months -= 1
        prev_month = today.month - 1 or 12
        prev_year = today.year if today.month > 1 else today.year - 1
        days_in_prev_month = calendar.monthrange(prev_year, prev_month)[1]
        days += days_in_prev_month
        
    if months < 0:
        years -= 1
        months += 12
        
    parts = [f"{years} {'yr' if years == 1 else 'yrs'}"]
    if months > 0:
        parts.append(f"{months} {'mo' if months == 1 else 'mos'}")
    if days > 0:
        parts.append(f"{days} {'day' if days == 1 else 'days'}")
        
    return ", ".join(parts)

age_text = calculate_age_ymd(2005, 1, 23)

with open("README.md", "r", encoding="utf-8") as file:
    content = file.read()

updated_content = re.sub(
    r"<!-- s -->.*?<!-- e -->",
    f"<!-- s -->{age_text}<!-- e -->",
    content,
    flags=re.DOTALL,
)

with open("README.md", "w", encoding="utf-8") as file:
    file.write(updated_content)
