# North Atlantic Sea Surface Temperature Trends (1980–2025)

## Introduction

This project's goal is to see how sea surface temperatures in the North Atlantic Ocean have changed from 1980 to 2025 by looking at long term temperature trends and examining how temperatures vary throughout the year and at different locations.

Sea surface temperature is an important climate factor because the ocean absorbs a lot of heat. Changes in sea surface temperatures can help for understanding patterns in ocean and global warming.

For this project, I used NOAA's Extended Reconstructed Sea Surface Temperature dataset, which is linked below. Using Python and xarray, I calculated annual average temperatures, examined monthly temperature patterns, and made diagrams for sea surface temperatures across the North Atlantic.

## Data and Methods

The dataset I used for this project is NOAA's Extended Reconstructed Sea Surface Temperature version 5 (ERSST v5), which provides monthly sea surface temperatures on a 2° latitude-longitude grid.

Dataset link: https://psl.noaa.gov/thredds/dodsC/Datasets/noaa.ersst.v5/sst.mnmean.nc

I selected data from January of 1980 through December of 2025, covering the North Atlantic between 0°N and 60°N and approximately 80°W to 2°W, with values being estimated off of a Google search. I chose to exclude missing values, usually which come from land areas, from the temperature calculations.

To calculate regional average temperatures, I used latitude based weights calculated using cosine of each latitude. This is because 2° does not reflect the same area across the globe due to the curvature, meaning areas nearer the equator would have higher area.

I then calculated annual average temperatures, monthly averages, and the average temperature at each grid cell from the region. A linear regression was also used to estimate the overall warming trend in degrees celsius per decade, since I felt using a per year basis would not reflect substantial enough results to be worth mentioning.

## Results

### Figure 1: Annual Sea Surface Temperature Trends

The first part of the analysis studies how average North Atlantic sea surface temperatures changed from 1980 to 2025. I calculated the annual averages using area weighted monthly temperatures and included a linear trend estimator for the rate of warming.

The results show an overall warming trend of approximately 0.22°C per decade. Temperatures increased over the period, although there were some fluctuations in some years. The highest annual average in this period was in 2024, at roughly 22.19°C.

### Figure 2: Monthly Sea Surface Temperature Patterns

For the second part, I looked at how sea surface temperatures change depending on the month of the year. I grouped the temperatures by month across all 46 years and calculated the average for each month.

The graph shows that temperatures are coldest in March at around 19.10°C and warmest in August at around 23.96°C. This means that there is a difference of about 4.86°C between the coldest and warmest months, though temperatures generally increase during the spring and summer before decreasing again during fall and winter.

### Figure 3: Geographic Sea Surface Temperature Distribution

For the third figure for the project, I took a look at how different sea surface temperatures were at different locations in the North Atlantic. I chose to calculate the average temperature at each grid cell from 1980 to 2025, instead of averaging across the entire region.

The map shows that temperatures are warmer closer to the equator and become colder as latitude increases. Some of the southern areas have average temperatures above 25°C, whereas the northern region has areas that are much colder.

## Conclusion and Limitations

Overall, it is clear that the results reflect rising sea surface temperatures in the North Atlantic between 1980 and 2025.

However, there are some limitations to this analysis. First, I only looked at a rectangular region of the North Atlantic, which does not perfectly match the boundaries of the ocean. Also, the NOAA dataset contains reconstructed temperature estimates, meaning the values may not be completely accurate, especially in areas with fewer observations.

One possible improvement would be to compare different parts of the North Atlantic separately to see whether some regions are warming faster than others.

## Running the Project

The project uses Python 3.12 and requires an internet connection to access the NOAA dataset.

To install the required libraries, run:

```bash
python -m pip install -r requirements.txt
```

Then open notebooks/final_analysis.ipynb in Jupyter or VS Code, making sure the notebook's working directory is set to notebooks/. Run the cells in order, starting from the first cell.

To run the tests from the main project folder:

```bash
python -m pytest tests/ -v
```

## Project Files

- `notebooks/final_analysis.ipynb` — Main notebook containing the analysis and figures
- `src/analysis_tools.py` — Three reusable functions for selecting data and calculating averages
- `tests/test_analysis_tools.py` — Tests for the functions
- `figures/` — Three saved figures
- `requirements.txt` — Required Python libraries