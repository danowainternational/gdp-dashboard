import math
from pathlib import Path

import pandas as pd


MIN_YEAR = 1960
MAX_YEAR = 2022


def load_gdp_data(filepath):
    """Read GDP CSV and pivot year columns into rows.

    Returns a DataFrame with columns: Country Code, Year, GDP.
    """
    raw_gdp_df = pd.read_csv(filepath)
    gdp_df = raw_gdp_df.melt(
        ['Country Code'],
        [str(x) for x in range(MIN_YEAR, MAX_YEAR + 1)],
        'Year',
        'GDP',
    )
    gdp_df['Year'] = pd.to_numeric(gdp_df['Year'])
    return gdp_df


def filter_gdp_data(gdp_df, selected_countries, from_year, to_year):
    """Filter GDP DataFrame by country codes and year range (inclusive)."""
    return gdp_df[
        (gdp_df['Country Code'].isin(selected_countries))
        & (gdp_df['Year'] <= to_year)
        & (from_year <= gdp_df['Year'])
    ]


def calculate_growth(first_gdp, last_gdp):
    """Return (growth_label, delta_color) for a country's GDP metric.

    If *first_gdp* is NaN the growth is marked as not available.
    """
    if math.isnan(first_gdp):
        return 'n/a', 'off'
    growth = f'{last_gdp / first_gdp:,.2f}x'
    delta_color = 'normal'
    return growth, delta_color


def format_gdp_billions(gdp):
    """Convert a raw GDP number to a human-readable billions string."""
    return f'{gdp / 1_000_000_000:,.0f}B'
