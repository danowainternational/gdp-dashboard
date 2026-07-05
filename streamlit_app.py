import streamlit as st
import pandas as pd
import math
from pathlib import Path

# Set the title and favicon that appear in the Browser's tab bar.
st.set_page_config(
    page_title='GDP dashboard',
    page_icon=':earth_americas:', # This is an emoji shortcode. Could be a URL too.
)

# -----------------------------------------------------------------------------
# Declare some useful functions.

MIN_YEAR = 1960
MAX_YEAR = 2022

@st.cache_data
def get_gdp_data():
    """Grab GDP data from a CSV file.

    This uses caching to avoid having to read the file every time. If we were
    reading from an HTTP endpoint instead of a file, it's a good idea to set
    a maximum age to the cache with the TTL argument: @st.cache_data(ttl='1d')

    Raises:
        RuntimeError: if the data file is missing, unreadable, or does not
            contain the expected columns. The message is safe to surface to
            the user.
    """

    # Instead of a CSV on disk, you could read from an HTTP endpoint here too.
    DATA_FILENAME = Path(__file__).parent/'data/gdp_data.csv'

    try:
        raw_gdp_df = pd.read_csv(DATA_FILENAME)
    except FileNotFoundError as exc:
        raise RuntimeError(f'GDP data file not found at {DATA_FILENAME}.') from exc
    except (pd.errors.EmptyDataError, pd.errors.ParserError) as exc:
        raise RuntimeError(
            f'GDP data file at {DATA_FILENAME} could not be parsed: {exc}'
        ) from exc

    # The data above has columns like:
    # - Country Name
    # - Country Code
    # - [Stuff I don't care about]
    # - GDP for 1960
    # - GDP for 1961
    # - GDP for 1962
    # - ...
    # - GDP for 2022
    #
    # ...but I want this instead:
    # - Country Name
    # - Country Code
    # - Year
    # - GDP
    #
    # So let's pivot all those year-columns into two: Year and GDP
    year_columns = [str(x) for x in range(MIN_YEAR, MAX_YEAR + 1)]
    missing_columns = [
        column
        for column in ('Country Code', *year_columns)
        if column not in raw_gdp_df.columns
    ]
    if missing_columns:
        raise RuntimeError(
            'GDP data file is missing expected columns: '
            f'{", ".join(missing_columns)}.'
        )

    gdp_df = raw_gdp_df.melt(
        ['Country Code'],
        year_columns,
        'Year',
        'GDP',
    )

    # Convert years from string to integers. errors='raise' (the default)
    # makes malformed year values fail loudly instead of silently becoming NaN.
    gdp_df['Year'] = pd.to_numeric(gdp_df['Year'])

    return gdp_df

try:
    gdp_df = get_gdp_data()
except RuntimeError as exc:
    st.error(str(exc))
    st.stop()

# -----------------------------------------------------------------------------
# Draw the actual page

# Set the title that appears at the top of the page.
'''
# :earth_americas: GDP dashboard

Browse GDP data from the [World Bank Open Data](https://data.worldbank.org/) website. As you'll
notice, the data only goes to 2022 right now, and datapoints for certain years are often missing.
But it's otherwise a great (and did I mention _free_?) source of data.
'''

# Add some spacing
''
''

min_value = gdp_df['Year'].min()
max_value = gdp_df['Year'].max()

from_year, to_year = st.slider(
    'Which years are you interested in?',
    min_value=min_value,
    max_value=max_value,
    value=[min_value, max_value])

countries = gdp_df['Country Code'].unique()

if not len(countries):
    st.warning("Select at least one country")

selected_countries = st.multiselect(
    'Which countries would you like to view?',
    countries,
    ['DEU', 'FRA', 'GBR', 'BRA', 'MEX', 'JPN'])

''
''
''

# Filter the data
filtered_gdp_df = gdp_df[
    (gdp_df['Country Code'].isin(selected_countries))
    & (gdp_df['Year'] <= to_year)
    & (from_year <= gdp_df['Year'])
]

st.header('GDP over time', divider='gray')

''

st.line_chart(
    filtered_gdp_df,
    x='Year',
    y='GDP',
    color='Country Code',
)

''
''


first_year = gdp_df[gdp_df['Year'] == from_year]
last_year = gdp_df[gdp_df['Year'] == to_year]

st.header(f'GDP in {to_year}', divider='gray')

''

cols = st.columns(4)

for i, country in enumerate(selected_countries):
    col = cols[i % len(cols)]

    with col:
        first_gdp_values = first_year[first_year['Country Code'] == country]['GDP']
        last_gdp_values = last_year[last_year['Country Code'] == country]['GDP']

        # A selected country may have no row for the chosen year. Guard the
        # positional access so a missing datapoint doesn't crash the whole app.
        if first_gdp_values.empty or last_gdp_values.empty:
            st.metric(
                label=f'{country} GDP',
                value='n/a',
                delta='n/a',
                delta_color='off',
            )
            continue

        first_gdp = first_gdp_values.iat[0] / 1000000000
        last_gdp = last_gdp_values.iat[0] / 1000000000

        if math.isnan(first_gdp) or math.isnan(last_gdp) or first_gdp == 0:
            growth = 'n/a'
            delta_color = 'off'
        else:
            growth = f'{last_gdp / first_gdp:,.2f}x'
            delta_color = 'normal'

        value = 'n/a' if math.isnan(last_gdp) else f'{last_gdp:,.0f}B'

        st.metric(
            label=f'{country} GDP',
            value=value,
            delta=growth,
            delta_color=delta_color
        )
