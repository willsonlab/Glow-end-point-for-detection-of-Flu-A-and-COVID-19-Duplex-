#!/usr/bin/env python
# coding: utf-8

# In[ ]:


#background subtracted RGB peak max average and area

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import find_peaks
from scipy.integrate import trapz

# Read data from Excel file
excel_file = "/Users/Anjali/Desktop/Lab July 2024/Flu A All/Flu A Taqman Probe/Flu covid multiplex/2024/7 Nov 24/7 Nov 24 Glow/172916/172916 BGC GCorr IP.xlsx"
df = pd.read_excel(excel_file)

# Extracting x and y values from the DataFrame
x_values = df['D']
y_values1 = df['Red ROX']
y_values2 = df['Green Cy2']
y_values3 = df['Blue']

# Plotting the 2D graph
plt.plot(x_values, y_values1, label='Red Channel', color='red')
plt.plot(x_values, y_values2, label='Green Channel', color='green')
plt.plot(x_values, y_values3, label='Blue Channel', color='blue')

# Adding labels to the axes
plt.xlabel('Position (pixels)')
plt.ylabel('Intensity')

# Setting the limits for both x and y axes
plt.xlim(0)
plt.ylim(min(min(y_values1), min(y_values2), min(y_values3)) - 5,
         max(max(y_values1), max(y_values2), max(y_values3)) + 5)

# Adding a legend to the graph and placing it in the left top corner
plt.legend(loc='upper left')

# Define the segments based on x-axis values
segments = [
    (45, 105),
    (175, 235),
    (315, 375),
    (450, 510),
    (585, 645),
    (720, 780),
    (855, 915),
    (995, 1055)
]


# Initialize lists to store results
results = []

# Highlight the segments on the plot
for segment in segments:
    plt.axvspan(segment[0], segment[1], color='gray', alpha=0.3)

# Function to calculate the area under the curve (AUC) and find peaks within a segment
def calculate_area_and_peaks(y_values, x_values, segment):
    x_segment = x_values[(x_values >= segment[0]) & (x_values <= segment[1])]
    y_segment = y_values[(x_values >= segment[0]) & (x_values <= segment[1])]
    
    # Calculate area under the curve using trapezoidal rule
    area = trapz(y_segment, x_segment)

    # Find peaks within the segment
    peaks, _ = find_peaks(y_segment)
    peak_values = y_segment.iloc[peaks] if len(peaks) > 0 else []
    avg_peak = peak_values.mean() if len(peak_values) > 0 else 0

    return area, avg_peak

# Calculate the area and average peak values for each segment
for segment in segments:
    area_r, avg_peak_r = calculate_area_and_peaks(y_values1, x_values, segment)
    area_g, avg_peak_g = calculate_area_and_peaks(y_values2, x_values, segment)
    area_b, avg_peak_b = calculate_area_and_peaks(y_values3, x_values, segment)

    # Calculate the ratios (Red/Green, Red/Blue, Green/Red, Green/Blue)
    red_green = avg_peak_r / avg_peak_g if avg_peak_g != 0 else np.nan
    red_blue = avg_peak_r / avg_peak_b if avg_peak_b != 0 else np.nan
    green_red = avg_peak_g / avg_peak_r if avg_peak_r != 0 else np.nan
    green_blue = avg_peak_g / avg_peak_b if avg_peak_b != 0 else np.nan

    # Append results for the segment
    results.append({
        'Segment': segment,
        'Area_Red': area_r,
        'Area_Green': area_g,
        'Area_Blue': area_b,
        'Avg_Peak_Red': avg_peak_r,
        'Avg_Peak_Green': avg_peak_g,
        'Avg_Peak_Blue': avg_peak_b,
        'Red/Green': red_green,
        'Red/Blue': red_blue,
        'Green/Red': green_red,
        'Green/Blue': green_blue
    })

# Convert results to a DataFrame
results_df = pd.DataFrame(results)

# Save the DataFrame to an Excel file

output_excel_file = "/Users/Anjali/Desktop/Lab July 2024/Flu A All/Flu A Taqman Probe/Flu covid multiplex/2024/7 Nov 24/7 Nov 24 Glow/Output BGC GCorr/172916 BGC GCorr_OP_60_AVG_Peak_max_BGC GCorr1.xlsx"
results_df.to_excel(output_excel_file, index=False)

# Print a message indicating the successful export
print(f"Results exported to {output_excel_file}")

# Save the 2D graph as an image file
output_graph_file = "/Users/Anjali/Desktop/Lab July 2024/Flu A All/Flu A Taqman Probe/Flu covid multiplex/2024/7 Nov 24/7 Nov 24 Glow/Output BGC GCorr/172916 BGC GCorr_OP_60_AVG_Peak_max_BGC GCorr1.png"
plt.savefig(output_graph_file)

# Print a message indicating the successful export
print(f"Graph saved to {output_graph_file}")

# Display the graph
plt.show()

