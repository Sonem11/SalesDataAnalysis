# Sales Data Analysis

## Project Overview
This project demonstrates business data analysis and visualization using Python.  
We analyze a dataset of product sales across different regions, calculate total and average sales, and visualize distributions and trends.

## Technologies Used
- Python 3.14
- Pandas (data analysis)
- Matplotlib (visualization)

## Dataset
File: `sales.csv`

Region,Product,UnitsSold,Revenue
Belgrade,Laptops,120,96000
Novi Sad,Smartphones,200,80000
Niš,Tablets,150,45000
Kragujevac,Monitors,90,27000
Subotica,Headphones,300,15000


## Scripts
- `analysis.py` → Calculates total revenue, average units sold, and best/worst performing products.  
- `chart.py` → Creates bar charts showing revenue and units sold per region.  
- `trend.py` → Creates line charts showing sales trends across regions.  

## How to Run
1. Install dependencies:
pip install pandas matplotlib
2. Run analysis:
python analysis.py
3. Run charts:
python chart.py
python trend.py


## Results
- Total and average sales are calculated and displayed in the console.  
- Bar charts show revenue and units sold per region.  
- Line charts show sales trends across regions.  

### Charts
![Revenue per Region](revenue.png)  
![Units Sold per Region](units.png)  

### Trends
![Revenue Trend](revenue_trend.png)  
![Units Sold Trend](units_trend.png)

