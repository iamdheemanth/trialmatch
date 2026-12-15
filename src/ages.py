"""Convert ClinicalTrials.gov age strings like '18 Years' or '6 Months' to years."""
import re
from typing import Optional

YEARS_PER_UNIT = {
    'year': 1.0,
    'month': 1 / 12,
    'week': 7 / 365.25,
    'day': 1 / 365.25,
    'hour': 1 / (365.25 * 24),
    'minute': 1 / (365.25 * 24 * 60),
}
_PATTERN = re.compile(r'^\s*(\d+(?:\.\d+)?)\s*([a-zA-Z]+)\s*$')

NO_LIMIT_MAX_YEARS = 100

def age_to_years(text: Optional[str]) -> Optional[float]:
    """Return age in years (unrounded: newborn trials use minutes), or None for no limit."""
    if text is None:
        return None
    t = text.strip().lower()
    if t in ('', 'n/a', 'na', 'none'):
        return None
    m = _PATTERN.match(t)
    if not m:
        raise ValueError(f'Unrecognized age format: {text!r}')
    value, unit = float(m.group(1)), m.group(2).rstrip('s')
    if unit not in YEARS_PER_UNIT:
        raise ValueError(f'Unknown age unit: {text!r}')
    return value * YEARS_PER_UNIT[unit]

def max_age_limit(text: Optional[str]) -> Optional[float]:
    """Upper age bound in years; None means no limit (missing or a 100+ placeholder)."""
    years = age_to_years(text)
    if years is None or years >= NO_LIMIT_MAX_YEARS:
        return None
    return years
