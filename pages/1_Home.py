import sys
from pathlib import Path

import streamlit as st

# Allow importing the shared data helpers from the repo root.
sys.path.append(str(Path(__file__).resolve().parent.parent))
from data_utils import get_property_data

st.set_page_config(page_title='Home · Horizon Realty', page_icon=':house_with_garden:', layout='wide')

properties_df = get_property_data()

# -----------------------------------------------------------------------------
# Hero section
'''
# :house_with_garden: Find your place with Horizon Realty

### Homes, condos, and villas across the country — matched to the way you live.

Horizon Realty pairs data-driven search with a hands-on team of local agents.
Whether you're buying your first studio or a waterfront estate, we help you find
it faster.
'''

''
if st.button(':mag: Browse all listings', type='primary'):
    st.switch_page('pages/2_Listings.py')

''
''

# -----------------------------------------------------------------------------
# Featured listings
st.header('Featured listings', divider='gray')
''

featured = properties_df.sort_values('price', ascending=False).head(3)
cols = st.columns(len(featured))
for col, (_, prop) in zip(cols, featured.iterrows()):
    with col:
        st.image(prop['image_url'], use_container_width=True)
        st.subheader(prop['title'])
        st.caption(f":round_pushpin: {prop['city']} · {prop['property_type']}")
        st.markdown(f"### ${prop['price']:,.0f}")
        st.write(
            f"{prop['bedrooms']} bd · {prop['bathrooms']} ba · {prop['area_sqft']:,} sqft"
        )

''
''

# -----------------------------------------------------------------------------
# Call to action
st.header('Ready when you are', divider='gray')
cta_left, cta_right = st.columns(2)
with cta_left:
    st.subheader('Talk to an agent')
    st.write('Our local experts are ready to answer questions and schedule tours.')
    if st.button('Meet the team'):
        st.switch_page('pages/4_Agents.py')
with cta_right:
    st.subheader('Send an inquiry')
    st.write('Tell us what you are looking for and we will follow up within a day.')
    if st.button('Contact us'):
        st.switch_page('pages/5_Contact.py')
