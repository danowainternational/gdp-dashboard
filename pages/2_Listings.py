import sys
from pathlib import Path

import streamlit as st

sys.path.append(str(Path(__file__).resolve().parent.parent))
from data_utils import get_property_data

st.set_page_config(page_title='Listings · Horizon Realty', page_icon=':house_with_garden:', layout='wide')

properties_df = get_property_data()

'''
# :cityscape: Property listings

Use the filters below to narrow down the listings.
'''
''

# -----------------------------------------------------------------------------
# Filters
with st.sidebar:
    st.header('Filters')

    price_min = int(properties_df['price'].min())
    price_max = int(properties_df['price'].max())
    price_range = st.slider(
        'Price range ($)',
        min_value=price_min,
        max_value=price_max,
        value=(price_min, price_max),
        step=5000,
        format='$%d',
    )

    bedroom_options = sorted(properties_df['bedrooms'].unique())
    selected_bedrooms = st.multiselect(
        'Bedrooms',
        bedroom_options,
        default=bedroom_options,
    )

    city_options = sorted(properties_df['city'].unique())
    selected_cities = st.multiselect(
        'City',
        city_options,
        default=city_options,
    )

    type_options = sorted(properties_df['property_type'].unique())
    selected_type = st.selectbox(
        'Property type',
        options=['All'] + type_options,
    )

# -----------------------------------------------------------------------------
# Apply filters
filtered = properties_df[
    (properties_df['price'] >= price_range[0])
    & (properties_df['price'] <= price_range[1])
    & (properties_df['bedrooms'].isin(selected_bedrooms if selected_bedrooms else bedroom_options))
    & (properties_df['city'].isin(selected_cities if selected_cities else city_options))
]

if selected_type != 'All':
    filtered = filtered[filtered['property_type'] == selected_type]

st.subheader(f'{len(filtered)} propert{"y" if len(filtered) == 1 else "ies"} found')
''

if filtered.empty:
    st.warning('No properties match your filters. Try widening your search.')
else:
    # Property cards, three per row.
    rows = list(filtered.iterrows())
    for start in range(0, len(rows), 3):
        cols = st.columns(3)
        for col, (_, prop) in zip(cols, rows[start:start + 3]):
            with col:
                with st.container(border=True):
                    st.image(prop['image_url'], use_container_width=True)
                    st.subheader(prop['title'])
                    st.markdown(f"### ${prop['price']:,.0f}")
                    st.caption(f":round_pushpin: {prop['city']} · {prop['property_type']}")
                    st.write(
                        f"{prop['bedrooms']} bd · {prop['bathrooms']} ba · "
                        f"{prop['area_sqft']:,} sqft"
                    )
                    if st.button('View details', key=f"view_{prop['id']}"):
                        st.session_state['selected_property_id'] = int(prop['id'])
                        st.switch_page('pages/3_Property_Detail.py')
