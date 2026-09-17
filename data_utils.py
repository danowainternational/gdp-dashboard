"""Shared data-loading helpers for the Horizon Realty site.

Kept separate from ``streamlit_app.py`` so the multipage views can reuse the
cached loaders without re-running the landing page.
"""

from pathlib import Path

import pandas as pd
import streamlit as st

DATA_DIR = Path(__file__).parent / 'data'


@st.cache_data
def get_property_data():
    """Load property listings from the bundled CSV.

    Uses caching so the file is only read once per session. If this were an
    HTTP endpoint instead of a local file, consider a TTL: @st.cache_data(ttl='1d')
    """
    return pd.read_csv(DATA_DIR / 'properties.csv')


@st.cache_data
def get_agent_data():
    """Derive a simple agent directory from the property listings."""
    properties_df = get_property_data()

    agents = (
        properties_df.groupby('agent_name')
        .agg(listings=('id', 'count'))
        .reset_index()
        .sort_values('listings', ascending=False)
    )

    # Deterministic contact details + headshots derived from the agent name.
    def _slug(name):
        return name.lower().replace(' ', '.')

    agents['email'] = agents['agent_name'].apply(lambda n: f"{_slug(n)}@horizonrealty.com")
    agents['phone'] = [f"(555) 0{i}0-1{i}{i}{i}" for i in range(1, len(agents) + 1)]
    agents['photo_url'] = agents['agent_name'].apply(
        lambda n: f"https://picsum.photos/seed/agent-{_slug(n)}/400/400"
    )
    agents['title'] = 'Real Estate Agent'

    return agents
