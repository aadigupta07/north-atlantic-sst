import numpy as np
# First function
# Previously already did this region separating when we narrowed down specific to north atlantic, but now we are making it general/reusable

def select_region(ds, start_year, end_year, lat_min, lat_max, lon_min, lon_max):
    """Select sea surface temperatures for a given region and time period."""
    # assumes latitude coordinates are stored in descending coordinates because of dataset

    if start_year > end_year:
        raise ValueError("Start year must be before end year")

    if lat_min > lat_max or lon_min > lon_max:
        raise ValueError("Invalid latitude or longitude range")
    
    return ds["sst"].sel(
        time=slice(f"{start_year}-01-01", f"{end_year}-12-31"),
        lat=slice(lat_max, lat_min),
        lon=slice(lon_min, lon_max)
    )


# Second function
# Three steps
# 1. calculate latitude weights to account for different grid-cell areas
# 2. calculate the area weighted average temperature for each month
# 3. group the monthly averages by year


def calculate_annual_mean(sst):
    """Calculate area-weighted annual average sea surface temperatures."""

    weights = np.cos(np.deg2rad(sst.lat))
    monthly_mean = sst.weighted(weights).mean(dim=["lat", "lon"])
    annual_mean = monthly_mean.groupby("time.year").mean()

    return annual_mean

# Last function
# groups by month instead of year
def calculate_monthly_mean(sst):
    """Calculate area-weighted monthly average sea surface temperatures."""

    weights = np.cos(np.deg2rad(sst.lat))
    monthly_mean = sst.weighted(weights).mean(dim=["lat", "lon"])
    seasonal_mean = monthly_mean.groupby("time.month").mean()

    return seasonal_mean
