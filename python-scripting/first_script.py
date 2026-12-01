# first_script.py
# Homework: Scripting Python Foundations
# I used football movies as my list of favorites to match my group topic.

def check_release(title, year):
    """Print whether the title came out before or after 2000.
    Return the title only if it came out after 2000."""
    if year < 2000:
        print(title + " was released before 2000.")
        return None
    else:
        print(title + " was released after 2000.")
        return title


recent_movies = []

favorite_movies = [
    ("Rudy", 1993),
    ("The Program", 1993),
    ("The Blind Side", 2009),
    ("Friday Night Lights", 2004),
    ("Draft Day", 2014),
    ("We Are Marshall", 2006),
]

for title, year in favorite_movies:
    result = check_release(title, year)
    if result is not None:
        recent_movies.append(result)

print(recent_movies)
