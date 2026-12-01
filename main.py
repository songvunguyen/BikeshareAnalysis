import numpy as np
import pandas as pd

def main():
    # read in the file
    df = pd.read_csv('data/SeoulBikeData.csv', encoding='ISO-8859-1')
    

    #rename column for easy reading
    oldnames = ['Rented Bike Count', 'Hour', 'Temperature(°C)', 'Humidity(%)', 'Wind speed (m/s)', 
            'Visibility (10m)', 'Dew point temperature(°C)','Solar Radiation (MJ/m2)', 'Rainfall(mm)', 
            'Snowfall (cm)', 'Seasons', 'Holiday']
    newnames = ['bike_count','hour','temp','hum','wind_speed','visibility','dew_pt_temp',
            'solar_rad','rainfall', 'snowfall', 'seasons', 'holiday']
    df = df.rename(columns=dict(zip(oldnames, newnames)))

    print(df.head())


if __name__ == "__main__":
    main()