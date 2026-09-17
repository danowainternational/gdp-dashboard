"""Shared helpers for the GDP dashboard."""

from pathlib import Path

import pandas as pd

# GDP values in the source data are expressed in raw currency units; dividing by
# this factor converts them to billions for display.
BILLION = 1_000_000_000


def load_gdp_data(data_filename, min_year, max_year):
    """Read the wide-format GDP CSV and return a tidy long-format DataFrame.

    The raw file has one column per year (e.g. ``1960`` ... ``2022``); this
    pivots those year-columns into ``Year`` and ``GDP`` columns.
    """
    raw_gdp_df = pd.read_csv(data_filename)

    gdp_df = raw_gdp_df.melt(
        ['Country Code'],
        [str(x) for x in range(min_year, max_year + 1)],
        'Year',
        'GDP',
    )

    gdp_df['Year'] = pd.to_numeric(gdp_df['Year'])

    return gdp_df


def filter_by_year(gdp_df, year):
    """Return the rows of ``gdp_df`` for a single ``year``."""
    return gdp_df[gdp_df['Year'] == year]


def gdp_in_billions(year_df, country):
    """Return the GDP (in billions) for ``country`` within a single-year frame."""
    return year_df[year_df['Country Code'] == country]['GDP'].iat[0] / BILLION
