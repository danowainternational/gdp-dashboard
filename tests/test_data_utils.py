import math
import textwrap
from io import StringIO
from pathlib import Path

import pandas as pd
import pytest

from data_utils import (
    MIN_YEAR,
    MAX_YEAR,
    calculate_growth,
    filter_gdp_data,
    format_gdp_billions,
    load_gdp_data,
)

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

SAMPLE_CSV = textwrap.dedent("""\
    "Country Name","Country Code","Indicator Name","Indicator Code",{year_cols}
    "TestLand","TST","GDP (current US$)","NY.GDP.MKTP.CD",{tst_vals}
    "OtherLand","OTH","GDP (current US$)","NY.GDP.MKTP.CD",{oth_vals}
""")


def _build_csv(tst_values, oth_values):
    """Build a minimal CSV string covering all year columns."""
    years = list(range(MIN_YEAR, MAX_YEAR + 1))
    year_cols = ",".join(f'"{y}"' for y in years)

    def _pad(vals):
        padded = vals + [""] * (len(years) - len(vals))
        return ",".join(str(v) for v in padded)

    return SAMPLE_CSV.format(
        year_cols=year_cols,
        tst_vals=_pad(tst_values),
        oth_vals=_pad(oth_values),
    )


@pytest.fixture
def sample_csv_path(tmp_path):
    """Write a small CSV and return its path."""
    tst = [100, 200, 300] + [""] * 60
    oth = [50, "", 150] + [""] * 60
    csv_text = _build_csv(tst, oth)
    p = tmp_path / "gdp.csv"
    p.write_text(csv_text)
    return p


@pytest.fixture
def sample_df(sample_csv_path):
    return load_gdp_data(sample_csv_path)


# ---------------------------------------------------------------------------
# load_gdp_data
# ---------------------------------------------------------------------------


class TestLoadGdpData:
    def test_returns_dataframe(self, sample_csv_path):
        df = load_gdp_data(sample_csv_path)
        assert isinstance(df, pd.DataFrame)

    def test_columns(self, sample_csv_path):
        df = load_gdp_data(sample_csv_path)
        assert list(df.columns) == ["Country Code", "Year", "GDP"]

    def test_year_is_integer(self, sample_csv_path):
        df = load_gdp_data(sample_csv_path)
        assert pd.api.types.is_integer_dtype(df["Year"])

    def test_year_range(self, sample_csv_path):
        df = load_gdp_data(sample_csv_path)
        assert df["Year"].min() == MIN_YEAR
        assert df["Year"].max() == MAX_YEAR

    def test_row_count(self, sample_csv_path):
        df = load_gdp_data(sample_csv_path)
        n_years = MAX_YEAR - MIN_YEAR + 1
        assert len(df) == 2 * n_years  # 2 countries

    def test_country_codes(self, sample_csv_path):
        df = load_gdp_data(sample_csv_path)
        assert set(df["Country Code"].unique()) == {"TST", "OTH"}

    def test_gdp_values_parsed(self, sample_csv_path):
        df = load_gdp_data(sample_csv_path)
        tst_1960 = df[(df["Country Code"] == "TST") & (df["Year"] == 1960)]["GDP"].iat[0]
        assert tst_1960 == 100.0

    def test_missing_gdp_is_nan(self, sample_csv_path):
        df = load_gdp_data(sample_csv_path)
        oth_1961 = df[(df["Country Code"] == "OTH") & (df["Year"] == 1961)]["GDP"].iat[0]
        assert math.isnan(oth_1961)

    def test_real_data_file(self):
        real_path = Path(__file__).resolve().parent.parent / "data" / "gdp_data.csv"
        if not real_path.exists():
            pytest.skip("Real data file not present")
        df = load_gdp_data(real_path)
        assert len(df) > 0
        assert "Country Code" in df.columns


# ---------------------------------------------------------------------------
# filter_gdp_data
# ---------------------------------------------------------------------------


class TestFilterGdpData:
    def test_filter_single_country(self, sample_df):
        result = filter_gdp_data(sample_df, ["TST"], MIN_YEAR, MAX_YEAR)
        assert set(result["Country Code"].unique()) == {"TST"}

    def test_filter_multiple_countries(self, sample_df):
        result = filter_gdp_data(sample_df, ["TST", "OTH"], MIN_YEAR, MAX_YEAR)
        assert set(result["Country Code"].unique()) == {"TST", "OTH"}

    def test_filter_no_countries(self, sample_df):
        result = filter_gdp_data(sample_df, [], MIN_YEAR, MAX_YEAR)
        assert len(result) == 0

    def test_filter_nonexistent_country(self, sample_df):
        result = filter_gdp_data(sample_df, ["ZZZ"], MIN_YEAR, MAX_YEAR)
        assert len(result) == 0

    def test_filter_year_range(self, sample_df):
        result = filter_gdp_data(sample_df, ["TST"], 1970, 1980)
        assert result["Year"].min() >= 1970
        assert result["Year"].max() <= 1980
        assert len(result) == 11  # 1970–1980 inclusive

    def test_filter_single_year(self, sample_df):
        result = filter_gdp_data(sample_df, ["TST"], 2000, 2000)
        assert len(result) == 1
        assert result["Year"].iat[0] == 2000

    def test_filter_full_range(self, sample_df):
        n_years = MAX_YEAR - MIN_YEAR + 1
        result = filter_gdp_data(sample_df, ["TST", "OTH"], MIN_YEAR, MAX_YEAR)
        assert len(result) == 2 * n_years

    def test_filter_preserves_columns(self, sample_df):
        result = filter_gdp_data(sample_df, ["TST"], MIN_YEAR, MAX_YEAR)
        assert list(result.columns) == ["Country Code", "Year", "GDP"]


# ---------------------------------------------------------------------------
# calculate_growth
# ---------------------------------------------------------------------------


class TestCalculateGrowth:
    def test_normal_growth(self):
        label, color = calculate_growth(100.0, 200.0)
        assert label == "2.00x"
        assert color == "normal"

    def test_no_growth(self):
        label, color = calculate_growth(100.0, 100.0)
        assert label == "1.00x"
        assert color == "normal"

    def test_large_growth(self):
        label, color = calculate_growth(1.0, 1000.0)
        assert label == "1,000.00x"
        assert color == "normal"

    def test_fractional_decline(self):
        label, color = calculate_growth(200.0, 100.0)
        assert label == "0.50x"
        assert color == "normal"

    def test_nan_first_gdp(self):
        label, color = calculate_growth(float("nan"), 500.0)
        assert label == "n/a"
        assert color == "off"

    def test_nan_returns_correct_types(self):
        label, color = calculate_growth(float("nan"), 0.0)
        assert isinstance(label, str)
        assert isinstance(color, str)

    def test_very_small_base(self):
        label, color = calculate_growth(0.001, 1000.0)
        assert color == "normal"
        assert "x" in label


# ---------------------------------------------------------------------------
# format_gdp_billions
# ---------------------------------------------------------------------------


class TestFormatGdpBillions:
    def test_one_billion(self):
        assert format_gdp_billions(1_000_000_000) == "1B"

    def test_sub_billion(self):
        assert format_gdp_billions(500_000_000) == "0B"

    def test_large_value(self):
        assert format_gdp_billions(21_000_000_000_000) == "21,000B"

    def test_zero(self):
        assert format_gdp_billions(0) == "0B"

    def test_negative(self):
        assert format_gdp_billions(-2_000_000_000) == "-2B"

    def test_fractional_billion(self):
        result = format_gdp_billions(1_500_000_000)
        assert result == "2B"  # rounds to nearest
