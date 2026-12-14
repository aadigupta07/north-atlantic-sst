# Dataset

This project uses NOAA's Extended Reconstructed Sea Surface Temperature dataset.

The dataset provides monthly sea surface temperatures on a 2° latitude-longitude grid.

Data source:
https://psl.noaa.gov/thredds/dodsC/Datasets/noaa.ersst.v5/sst.mnmean.nc

The analysis uses data from January 1980 through December 2025, covering the North Atlantic between 0°N and 60°N and approximately 80°W to 2°W.

The notebook accesses the data directly from NOAA using xarray, so the full dataset is not stored in this repository. An internet connection is required to run the analysis.