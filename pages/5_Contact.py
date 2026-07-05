import sys
from pathlib import Path

import streamlit as st

sys.path.append(str(Path(__file__).resolve().parent.parent))
from data_utils import get_property_data

st.set_page_config(page_title='Contact · Horizon Realty', page_icon=':house_with_garden:', layout='wide')

properties_df = get_property_data()

'''
# :envelope_with_arrow: Contact us

Have a question or want to schedule a tour? Send us a message and an agent will
get back to you within one business day.
'''
''

property_options = ['General inquiry'] + properties_df['title'].tolist()
default_property = st.session_state.get('inquiry_property', 'General inquiry')
if default_property not in property_options:
    default_property = 'General inquiry'

with st.form('contact_form', clear_on_submit=True):
    name = st.text_input('Name')
    email = st.text_input('Email')
    property_of_interest = st.selectbox(
        'Property of interest',
        options=property_options,
        index=property_options.index(default_property),
    )
    message = st.text_area('Message', height=150)
    submitted = st.form_submit_button('Send inquiry', type='primary')

if submitted:
    if not name or not email or not message:
        st.error('Please fill in your name, email, and message.')
    elif '@' not in email:
        st.error('Please enter a valid email address.')
    else:
        st.success(
            f"Thanks, {name}! We received your inquiry about "
            f"'{property_of_interest}' and will reply to {email} soon."
        )
        st.session_state.pop('inquiry_property', None)
