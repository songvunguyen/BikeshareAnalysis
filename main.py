import numpy as np
import pandas as pd

def main():
    # read in the file
    df = pd.read_csv('data/SeoulBikeData.csv', encoding='ISO-8859-1')
    
    # Keep only rows where functioning day equal yes because that where bikeshare service is open
    df = df[df['Functioning Day'] == 'Yes']
    
    # Remove functioning day and date column since it not relate to my analysis
    df = df.drop(columns=['Date', 'Functioning Day'])
    
    #rename column for easy reading
    oldnames = ['Rented Bike Count', 'Hour', 'Temperature(°C)', 'Humidity(%)', 'Wind speed (m/s)', 
            'Visibility (10m)', 'Dew point temperature(°C)','Solar Radiation (MJ/m2)', 'Rainfall(mm)', 
            'Snowfall (cm)', 'Seasons', 'Holiday']
    newnames = ['bike_count','hour','temp','hum','wind_speed','visibility','dew_pt_temp',
            'solar_rad','rainfall', 'snowfall', 'seasons', 'holiday']
    df = df.rename(columns=dict(zip(oldnames, newnames)))

    #factorize string column for machine learning
    df[['seasons', 'holiday']] = df[['seasons', 'holiday']].apply(lambda x: pd.factorize(x)[0])
    print(df.head())

    # Save cleaned dataset
    df.to_csv("data/CleanedBikeData.csv", index=False)


if __name__ == "__main__":
    main()