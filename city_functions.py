"""
Purpose: This is a function that format city and country name
Author: Gnalen Mara
Date: 04/04/2026
Starter code: none
"""
def city_country(city, country, population=None):
    """Return a string of the form 'City, Country - population xxx'."""
    if population:
        return f"{city.title()}, {country.title()} - population {population}"
    else:      
        return f"{city.title()}, {country.title()}"
