# CIUP Collège Néerlandais Climate Reads

Climate monitoring and analysis at Collège Néerlandais, Paris - A Jupyter Book with visualizations of climate readings.

__NOTE:__
This is not a scientific paper, and more meant as a fun experiment. I am not trying to prove anything. I just want to show the data.

## Goal

This started because in the Collège Néerlandais it can get quite cold in the winter.
The reason is a mix of defective heaters & single glass windows. Some people were apparently shivering in the cold.
I decided to take "hard proof" to see if the rooms are really that cold compared to the outdoor temperature.

In addition, I also measure the humidity and CO2 levels, which were an additional feature the Airvalent has.

I use the Open Source information from the French weather station _Météo-France Paris-Montsouris_.

To ensure the data is not too dense, I will take the average of each day & night from both inside and outside
and show it in the graph. You can turn on in the Jupyter notebook a checkmark that gives
you more information density which takes the average of each hour from both inside and outside.

## Data Collection Period

__Start date:__ December 17, 2025
__Status:__ Ongoing

_Note: This project is still inprogress - the notebooks and graphs will be updated as more data is gathered._

## Tools

I used the [Airvalent](https://airvalent.com/) Premium model to measure the indoor temperature, humidity & CO2 PPM.

__Technical Specifications:__

- __CO₂ Sensor__: Sensirion SCD41 - A high-precision photoacoustic NDIR (Non-Dispersive Infrared) sensor using Swiss technology
  - How it works: Infrared light is absorbed by CO₂ molecules, causing them to vibrate and create pressure changes detected by a microphone
  - Automatic Self-Calibration (ASC) feature for maintaining accuracy over time
- __Temperature Sensor__: Measures from -10°C to +50°C operating range
- __Humidity Sensor__: Measures relative humidity (RH%)

For more technical details about the Sensirion SCD41 sensor and measurement accuracy,
see this [detailed review](https://breathesafeair.com/airvalent-co2-review/).

## Results

[Link to deployed Jupyter Book or main findings - add screenshots of graphs here]

## Installation & Usage

1. Clone the repository:
2. Install dependencies: `pip install -r requirements.txt`
3. Open the Jupyter notebook: `jupyter notebook`

## License

Both the data & the code are under the GPLv3 license. You are free to use the data as long as you
make your research or code public.
