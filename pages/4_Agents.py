import sys
from pathlib import Path

import streamlit as st

sys.path.append(str(Path(__file__).resolve().parent.parent))
from data_utils import get_agent_data

st.set_page_config(page_title='Agents · Horizon Realty', page_icon=':house_with_garden:', layout='wide')

agents_df = get_agent_data()

'''
# :necktie: Meet our agents

Our local experts know their markets inside out. Reach out to any of them directly.
'''
''

# Agent cards, three per row.
rows = list(agents_df.iterrows())
for start in range(0, len(rows), 3):
    cols = st.columns(3)
    for col, (_, agent) in zip(cols, rows[start:start + 3]):
        with col:
            with st.container(border=True):
                st.image(agent['photo_url'], use_container_width=True)
                st.subheader(agent['agent_name'])
                st.caption(agent['title'])
                st.write(f":email: {agent['email']}")
                st.write(f":telephone_receiver: {agent['phone']}")
                st.write(f":house: {agent['listings']} active listing"
                         f"{'s' if agent['listings'] != 1 else ''}")
