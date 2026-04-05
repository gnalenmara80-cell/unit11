"""
Purpose: test for city_functions.py
Author: Gnalen Mara
Date: 04/04/2026
Starter code: none
"""
from city_functions import city_country
def test_city_country():
    result = city_country("Michigan", "United States")
    assert result == "Michigan, United States"
def test_city_country_population():
    result = city_country("Michigan", "United States", population=1000000)
    assert result == "Michigan, United States - population 1000000"