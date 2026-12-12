import numpy as np
import pandas as pd
import xarray as xr
import pytest

from src.analysis_tools import select_region, calculate_annual_mean, calculate_monthly_mean

# test for first function
def test_select_region():
    times = pd.date_range("2020-01-01", periods=24, freq="MS")
    lats = [60, 40, 20, 0]
    lons = [280, 300, 320]

    data = np.ones((24, 4, 3))
    ds = xr.Dataset(
        {"sst": (["time", "lat", "lon"], data)},
        coords={"time": times, "lat": lats, "lon": lons}
    )
    result = select_region(ds, 2020, 2020, 20, 60, 280, 300)
    assert result.shape == (12, 3, 2)
    # assert is the key thing for confirming the expected result


# Test for second function
# intentionally giving invalid year range in the future
def test_invalid_years():
    times = pd.date_range("2020-01-01", periods=12, freq="MS")
    data = np.ones((12, 2, 2))

    ds = xr.Dataset(
        {"sst": (["time", "lat", "lon"], data)},
        coords={"time": times, "lat": [60, 40], "lon": [280, 300]}
    )

    with pytest.raises(ValueError):
        select_region(ds, 2025, 2020, 40, 60, 280, 300)


def test_annual_mean():
    times = pd.date_range("2020-01-01", periods=24, freq="MS")
    lats = [0, 60]
    lons = [280, 300]

    data = np.full((24, 2, 2), 20.0)
    data[12:] = 25.0

    sst = xr.DataArray(
        data,
        coords={"time": times, "lat": lats, "lon": lons},
        dims=["time", "lat", "lon"]
    )

    result = calculate_annual_mean(sst)

    np.testing.assert_allclose(result.values, [20.0, 25.0])
    # just made all values the same for one year each, should return 20.0 and 25.0


# test for last function
def test_monthly_mean():
    times = pd.date_range("2020-01-01", periods=24, freq="MS")
    data = np.zeros((24, 2, 2))

    for i in range(24):
        data[i] = i % 12 + 10

    sst = xr.DataArray(
        data,
        coords={"time": times, "lat": [0, 60], "lon": [280, 300]},
        dims=["time", "lat", "lon"]
    )

    result = calculate_monthly_mean(sst)

    np.testing.assert_allclose(result.values, np.arange(10, 22))


# added this test because I realized I didn't actually test the weightage part
def test_latitude_weighting():
    times = pd.date_range("2020-01-01", periods=12, freq="MS")

    data = np.zeros((12, 2, 1))
    data[:, 0, :] = 20
    data[:, 1, :] = 10

    sst = xr.DataArray(
        data,
        coords={"time": times, "lat": [0, 60], "lon": [300]},
        dims=["time", "lat", "lon"]
    )

    result = calculate_annual_mean(sst)

    expected = (20 * 1 + 10 * 0.5) / 1.5
    np.testing.assert_allclose(result.values, [expected])