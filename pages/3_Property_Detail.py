import sys
from pathlib import Path

import streamlit as st

sys.path.append(str(Path(__file__).resolve().parent.parent))
from data_utils import get_property_data

st.set_page_config(page_title='Property detail · Horizon Realty', page_icon=':house_with_garden:', layout='wide')

properties_df = get_property_data()

'''
# :mag: Property detail
'''
''

# -----------------------------------------------------------------------------
# Property selection
ids = properties_df['id'].tolist()
default_id = st.session_state.get('selected_property_id', ids[0])
if default_id not in ids:
    default_id = ids[0]


def _label(pid):
    row = properties_df.loc[properties_df['id'] == pid].iloc[0]
    return f"{row['title']} — {row['city']}"


selected_id = st.selectbox(
    'Select a property',
    options=ids,
    index=ids.index(default_id),
    format_func=_label,
)
st.session_state['selected_property_id'] = selected_id

prop = properties_df.loc[properties_df['id'] == selected_id].iloc[0]

''
st.header(prop['title'], divider='gray')

# -----------------------------------------------------------------------------
# Image gallery (single source image shown at a few crops as a mock gallery).
gallery_cols = st.columns(3)
base = prop['image_url']
gallery_cols[0].image(base, use_container_width=True)
gallery_cols[1].image(f"https://picsum.photos/seed/prop{prop['id']}-b/800/500", use_container_width=True)
gallery_cols[2].image(f"https://picsum.photos/seed/prop{prop['id']}-c/800/500", use_container_width=True)

''
main, sidebar = st.columns([2, 1])

with main:
    st.markdown(f"## ${prop['price']:,.0f}")
    st.caption(f":round_pushpin: {prop['city']} · {prop['property_type']}")

    st.subheader('Description')
    st.write(prop['description'])

    st.subheader('Features')
    fcols = st.columns(4)
    fcols[0].metric('Bedrooms', int(prop['bedrooms']))
    fcols[1].metric('Bathrooms', int(prop['bathrooms']))
    fcols[2].metric('Area (sqft)', f"{prop['area_sqft']:,}")
    fcols[3].metric('Type', prop['property_type'])

with sidebar:
    with st.container(border=True):
        st.subheader('Contact agent')
        slug = str(prop['agent_name']).lower().replace(' ', '.')
        st.image(f"https://picsum.photos/seed/agent-{slug}/400/400", use_container_width=True)
        st.markdown(f"**{prop['agent_name']}**")
        st.write('Real Estate Agent')
        st.write(f":email: {slug}@horizonrealty.com")
        st.write(':telephone_receiver: (555) 010-1234')
        if st.button('Inquire about this property', type='primary'):
            st.session_state['inquiry_property'] = prop['title']
            st.switch_page('pages/5_Contact.py')
