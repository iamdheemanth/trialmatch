import pytest
from src.ages import age_to_years, max_age_limit

@pytest.mark.parametrize('text, expected', [
    ('18 Years', 18.0),
    ('6 Months', 0.5),
    ('1 Year', 1.0),
    ('52 Weeks', 52 * 7 / 365.25),
    ('28 Days', 28 / 365.25),
    ('  65 years ', 65.0),
])
def test_known_formats(text, expected):
    assert age_to_years(text) == pytest.approx(expected)

@pytest.mark.parametrize('text', [None, 'N/A', ''])
def test_missing_means_no_limit(text):
    assert age_to_years(text) is None

def test_minutes_are_not_rounded_to_zero():
    assert age_to_years('10 Minutes') > 0
    assert age_to_years('1 Minute') < age_to_years('10 Minutes')

@pytest.mark.parametrize('text', ['100 Years', '120 Years', '200 Years'])
def test_placeholder_max_ages_mean_no_limit(text):
    assert max_age_limit(text) is None

def test_real_max_age_kept():
    assert max_age_limit('65 Years') == 65.0

def test_unknown_unit_raises():
    with pytest.raises(ValueError):
        age_to_years('3 Fortnights')
