Tennessee Electricity Demand, 2001–2026

A data analysis project using public data from the U.S. Energy Information Administration (EIA). It examines Tennessee's monthly electricity sales, the sectors that use electricity, and how demand has changed over 25 years.

Questions
What caused Tennessee's sharp drop in electricity sales in 2020?
Has Tennessee's annual electricity demand grown since 2001?
Data
Source: EIA Electricity Data Browser, "Retail sales of electricity," Tennessee, monthly
Range: January 2001 to September 2026
Units: million kilowatt-hours (million kWh)
Sectors included: total, residential, commercial, and industrial. The "transportation" and "other" sectors were excluded because they are empty or zero for nearly the entire period.
Method

All analysis is in energy.py and uses Python, pandas, and matplotlib.

Loaded the CSV, skipping the four introductory note lines.
Retained only the four sector rows containing data.
Restructured the table so each month is a row and each sector is a column.
Converted text values to numbers and month labels to dates.
Checked the cleaned data against the original file and manually summed one year to verify the totals.
Charted monthly sales by sector for 2018–2022 and calculated annual totals for 2001–2025. Excluded 2026 from the annual totals because data are available only through September.
Findings
1. The 2020 decline was driven by businesses, not households

Tennessee electricity sales by sector, 2018–2022

In spring 2020, Tennessee's total electricity sales fell to 6,496 million kWh in May, the lowest monthly figure in the dataset. The decline was concentrated in the commercial and industrial sectors:

Sector	April 2019	April 2020	Change
Commercial	2,687	2,309	−14%
Industrial	1,742	1,510	−13%
Residential	2,691	2,679	about flat

Industrial sales in April 2020 were the lowest monthly industrial figure in the dataset. Residential use remained steady, consistent with more people staying home during COVID-19 shutdowns.

2. Demand remained flat for about 20 years, then reached a record high in 2025

Annual electricity sales in Tennessee

Tennessee's annual electricity sales remained near 100,000 million kWh (about 100 billion kWh) from 2001 to 2023. The two lowest totals were recorded in 2009 (94,907), during the Great Recession, and 2020 (95,005), during the COVID-19 pandemic.

In 2025, sales reached 107,053 million kWh, the highest annual total in the dataset. This exceeded the previous high of 106,718, set in 2007, and was about 11% higher than in 2001 (96,131).

Limitations
These data show what changed, not why. The 2025 record may reflect population growth, new factories, data centers, hotter or colder weather, or a combination of factors. This dataset alone cannot distinguish among these causes.
Annual totals for "total" are slightly higher than the sum of residential, commercial, and industrial sales because smaller sectors were excluded.
How to run
pip install pandas matplotlib
python energy.py

Place Retail_sales_of_electricity.csv in the same folder as energy.py.

Author

Stephen Matthews · B.S. student in Applied Artificial Intelligence, University of Tennessee, Knoxville
