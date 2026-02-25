#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import find_peaks

# Read data from Excel file
excel_file = "/Users/Anjali/Desktop/Lab July 2024/Covid Taqman/Taqman covid RTPCR/21 oct 24/205944 IP.xlsx"
df = pd.read_excel(excel_file)

# Extracting x and y values from the DataFrame
x_values = df['D']
y_values1 = df['R']
y_values2 = df['G']
y_values3 = df['B']

# Plotting the 2D graph with data from the Excel file
plt.plot(x_values, y_values1, label='Red Channel', color='red')
plt.plot(x_values, y_values2, label='Green Channel', color='green')
plt.plot(x_values, y_values3, label='Blue Channel', color='blue')

# Adding labels to the axes
plt.xlabel('Position (pixels)')
plt.ylabel('Intensity')

# Setting the limits for both x and y axes
plt.xlim(0)
plt.ylim(0, 40)

# Adding a legend to the graph and placing it in the left top corner
plt.legend(loc='upper left')

# Define the segments based on x-axis values
segments = [
    (150, 210),
    (285, 345),
    (425, 485),
    (555, 615),
    (690, 750),
    (820, 880),
    (960, 1020),
    (1095, 1155)
]


# Highlight the segments on the plot
for segment in segments:
    plt.axvspan(segment[0], segment[1], color='gray', alpha=0.3)

# Function to find peaks within a segment
def find_segment_peaks(y_values, x_values, segment):
    x_segment = x_values[(x_values >= segment[0]) & (x_values <= segment[1])]
    y_segment = y_values[(x_values >= segment[0]) & (x_values <= segment[1])]
    peaks, _ = find_peaks(y_segment)
    peak_values = y_segment.iloc[peaks]
    return peak_values

# Initialize a list to store results
results = []

# Process each segment
for segment in segments:
    # Extract peaks for each channel
    peaks_R_segment = find_segment_peaks(y_values1, x_values, segment)
    peaks_G_segment = find_segment_peaks(y_values2, x_values, segment)
    peaks_B_segment = find_segment_peaks(y_values3, x_values, segment)

    # Calculate average peak values
    avg_peak_R = peaks_R_segment.mean() if not peaks_R_segment.empty else 0
    avg_peak_G = peaks_G_segment.mean() if not peaks_G_segment.empty else 0
    avg_peak_B = peaks_B_segment.mean() if not peaks_B_segment.empty else 0

    # Calculate the area under the curve
    x_segment = x_values[(x_values >= segment[0]) & (x_values <= segment[1])]
    y1_segment = y_values1[(x_values >= segment[0]) & (x_values <= segment[1])]
    y2_segment = y_values2[(x_values >= segment[0]) & (x_values <= segment[1])]
    y3_segment = y_values3[(x_values >= segment[0]) & (x_values <= segment[1])]

    area1 = np.trapz(y1_segment, x_segment)
    area2 = np.trapz(y2_segment, x_segment)
    area3 = np.trapz(y3_segment, x_segment)

    # Calculate ratios
    ratio_red_green = area1 / area2 if area2 != 0 else 0
    ratio_red_blue = area1 / area3 if area3 != 0 else 0
    ratio_green_red = area2 / area1 if area1 != 0 else 0
    ratio_green_blue = area2 / area3 if area3 != 0 else 0
    ratio_blue_green = area3 / area2 if area2 != 0 else 0

    # Append the results for the segment
    results.append({
        'Segment': segment,
        'Avg_Peak_Red': avg_peak_R,
        'Avg_Peak_Green': avg_peak_G,
        'Avg_Peak_Blue': avg_peak_B,
        'Area_Red': area1,
        'Area_Green': area2,
        'Area_Blue': area3,
        'Ratio_Red_Green': ratio_red_green,
        'Ratio_Red_Blue': ratio_red_blue,
        'Ratio_Green_Red': ratio_green_red,
        'Ratio_Green_Blue': ratio_green_blue,
        'Ratio_Blue_Green': ratio_blue_green
    })

# Convert results to a DataFrame
results_df = pd.DataFrame(results)

# Save the DataFrame to an Excel file
output_excel_file = "/Users/Anjali/Desktop/Lab July 2024/Covid Taqman/Taqman covid RTPCR/21 oct 24/205944_OP.xlsx"
results_df.to_excel(output_excel_file, index=False)
print(f"Results exported to {output_excel_file}")

# Save the 2D graph as an image file
output_graph_file = "/Users/Anjali/Desktop/Lab July 2024/Covid Taqman/Taqman covid RTPCR/21 oct 24/205944_OP.png"
plt.savefig(output_graph_file)
print(f"Graph saved to {output_graph_file}")

# Display the graph
plt.show()


# In[ ]:




