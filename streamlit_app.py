import streamlit as st
import pandas as pd
from pathlib import Path

# Set the title and favicon that appear in the Browser's tab bar.
st.set_page_config(
    page_title='Horizon Realty',
    page_icon=':house_with_garden:', # This is an emoji shortcode. Could be a URL too.
    layout='wide',
)

# -----------------------------------------------------------------------------
# Declare some useful functions.

@st.cache_data
def get_property_data():
    """Grab property listing data from a CSV file.

    This uses caching to avoid having to read the file every time. If we were
    reading from an HTTP endpoint instead of a file, it's a good idea to set
    a maximum age to the cache with the TTL argument: @st.cache_data(ttl='1d')
    """

    # Instead of a CSV on disk, you could read from an HTTP endpoint here too.
    DATA_FILENAME = Path(__file__).parent/'data/properties.csv'
    properties_df = pd.read_csv(DATA_FILENAME)

    return properties_df

# -----------------------------------------------------------------------------
# Draw the actual page

'''
# :house_with_garden: Horizon Realty

Welcome to **Horizon Realty** — your partner in finding the perfect place to call home.
Browse our curated listings, meet our agents, and get in touch. Use the sidebar to
explore the site.
'''

''
''

properties_df = get_property_data()

col1, col2, col3 = st.columns(3)
col1.metric('Active Listings', f"{len(properties_df):,}")
col2.metric('Cities Served', f"{properties_df['city'].nunique():,}")
col3.metric('Median Price', f"${properties_df['price'].median():,.0f}")

''
st.header('Featured Listings', divider='gray')
''

featured = properties_df.sort_values('price', ascending=False).head(3)
cols = st.columns(len(featured))
for col, (_, prop) in zip(cols, featured.iterrows()):
    with col:
        st.image(prop['image_url'], use_container_width=True)
        st.subheader(prop['title'])
        st.caption(f":round_pushpin: {prop['city']} · {prop['property_type']}")
        st.markdown(f"**${prop['price']:,.0f}**")
        st.write(
            f"{prop['bedrooms']} bd · {prop['bathrooms']} ba · "
            f"{prop['area_sqft']:,} sqft"
        )

''
''
st.info('Ready to find your next home? Head to the **Listings** page from the sidebar '
        'to browse and filter properties, or visit **Contact** to reach out.')
