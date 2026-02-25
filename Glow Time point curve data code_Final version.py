#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import find_peaks

# Read data from Excel file
excel_file = "/Users/Anjali/Desktop/Lab July 2024/Flu A All/Flu A Taqman Probe/PCR and glow/udg pcr/Th UDG DOE/06 Arpil 23 Real time curve PI3/glow 10 april/NTC/timepointpcr S3/181541 IP.xlsx"
df = pd.read_excel(excel_file)

# Display the first few rows of the DataFrame
df.head()

# Extracting x and y values from the DataFrame
x_values = df['D']
y_values1 = df['R']
y_values2 = df['G']
y_values3 = df['B']
#y_values4 = df['G Cy2']

#x = y_values1
#peaks, _ = find_peaks(x, prominence=7, distance=50)
#print(x)
#print(peaks)
#print('Red peaks')
#print(y_values1[peaks])
#print('Green peaks')
#print(y_values2[peaks])
#print('Blue peaks')
#print(y_values3[peaks])

# Plotting the 2D graph with data from the Excel file
plt.plot(x_values, y_values1, label='Red Channel', color='red')
plt.plot(x_values, y_values2, label='Green Channel', color='green')
plt.plot(x_values, y_values3, label='Blue Channel', color='blue')
#plt.plot(x_values, y_values4, label='G Cy2', color='maroon')
#plt.plot(peaks, x[peaks], "x")

# Adding labels to the axes
plt.xlabel('Position (pixels)')
plt.ylabel('Intensity')

# Setting the limits for both x and y axes
plt.xlim(0)
plt.ylim(0, 30)

# Adding a legend to the graph and placing it in the left top corner
plt.legend(loc='upper left')

# Define the segments based on x-axis values
segments = [
    (100, 160),
    (240, 300),
    (380, 440),
    (520, 580),
    (655, 715),
    (800, 860),
    (940, 1000),
    (1080, 1140)

]

# Initialize lists to store results
results = []

# Highlight the segments on the plot
for segment in segments:
    plt.axvspan(segment[0], segment[1], color='gray', alpha=0.3)

# Function to find peaks within a segment
#def find_segment_peaks(y_values, x_values, segment):
#    x_segment = x_values[(x_values >= segment[0]) & (x_values <= segment[1])]
#    y_segment = y_values[(x_values >= segment[0]) & (x_values <= segment[1])]
#    peaks, _ = find_peaks(y_segment)
#    peak_values = y_segment.iloc[peaks]
#    return peak_values

# Calculate peak values and their averages for each segment
for segment in segments:
    peaks_r_segment = find_segment_peaks(y_values1, x_values, segment)
    peaks_g_segment = find_segment_peaks(y_values2, x_values, segment)
    peaks_b_segment = find_segment_peaks(y_values3, x_values, segment)
    #peaks_cy2_segment = find_segment_peaks(y_values4, x_values, segment)

    avg_peak_r = peaks_r_segment.mean() if len(peaks_r_segment) > 0 else 0
    avg_peak_g = peaks_g_segment.mean() if len(peaks_g_segment) > 0 else 0
    avg_peak_b = peaks_b_segment.mean() if len(peaks_b_segment) > 0 else 0
    #avg_peak_cy2 = peaks_cy2_segment.mean() if len(peaks_cy2_segment) > 0 else 0

    #avg_peak = (avg_peak_r + avg_peak_g + avg_peak_b + avg_peak_cy2) / 4

    results.append({
        'Segment': segment,
        'Avg_Peak_Red': avg_peak_r,
        'Avg_Peak_Green': avg_peak_g,
        'Avg_Peak_Blue': avg_peak_b,
        #'Avg_Peak_G Cy2': avg_peak_cy2,
        #'Avg_Peak': avg_peak
    })

# Define a function to calculate the baseline for each color segment
def calculate_baseline(y_values):
    baseline = np.min(y_values)  # Calculate baseline as the minimum value in the segment
    return baseline

# Calculate the area under the curve based on the change in background signal intensity for each segment
for segment in segments:
    x_segment = x_values[(x_values >= segment[0]) & (x_values <= segment[1])]
    y1_segment = y_values1[(x_values >= segment[0]) & (x_values <= segment[1])]
    y2_segment = y_values2[(x_values >= segment[0]) & (x_values <= segment[1])]
    y3_segment = y_values3[(x_values >= segment[0]) & (x_values <= segment[1])]
    #y4_segment = y_values4[(x_values >= segment[0]) & (x_values <= segment[1])]

    area1 = np.trapz(y1_segment, x_segment)
    area2 = np.trapz(y2_segment, x_segment)
    area3 = np.trapz(y3_segment, x_segment)
    #area4 = np.trapz(y4_segment, x_segment)

    print(f"Area under Red Channel (Segment {segment}): {area1}")
    print(f"Area under Green Channel (Segment {segment}): {area2}")
    print(f"Area under Blue Channel (Segment {segment}): {area3}")
    #print(f"Area under G Cy2 Channel (Segment {segment}): {area4}")

    # Calculate the ratios for each segment
    ratio_red_green = area1 / area2 if area2 != 0 else 0
    ratio_red_blue = area1 / area3 if area3 != 0 else 0
    ratio_green_red = area2 / area1 if area1 != 0 else 0
    ratio_green_blue = area2 / area3 if area3 != 0 else 0
    ratio_blue_green = area3 / area2 if area2 != 0 else 0

    print(f"Segment {segment}:")
    print(f"  Ratio of Red channel area to Green channel area: {ratio_red_green}")
    print(f"  Ratio of Red channel area to Blue channel area: {ratio_red_blue}")
    print(f"  Ratio of Green channel area to Red channel area: {ratio_green_red}")
    print(f"  Ratio of Green channel area to Blue channel area: {ratio_green_blue}")
    print(f"  Ratio of Blue channel area to Green channel area: {ratio_blue_green}")
    print("---")

    results.append({
        'Segment': segment,
        'Area_Red': area1,
        'Area_Green': area2,
        'Area_Blue': area3,
       # 'Area_G Cy2': area4,
        'Ratio_Red_Green': ratio_red_green,
        'Ratio_Red_Blue': ratio_red_blue,
        'Ratio_Green_Red': ratio_green_red,
        'Ratio_Green_Blue': ratio_green_blue,
        'Ratio_Blue_Green': ratio_blue_green
    })

# Convert results to a DataFrame
results_df = pd.DataFrame(results)

# Save the DataFrame to an Excel file
output_excel_file = "/Users/Anjali/Desktop/Lab July 2024/Flu A All/Flu A Taqman Probe/PCR and glow/udg pcr/Th UDG DOE/06 Arpil 23 Real time curve PI3/glow 10 april/NTC/timepointpcr S3/181541_OP_60_avg_peak.xlsx"
results_df.to_excel(output_excel_file, index=False)

# Print a message indicating the successful export
print(f"Results exported to {output_excel_file}")

# Save the 2D graph as an image file
output_graph_file = "/Users/Anjali/Desktop/Lab July 2024/Flu A All/Flu A Taqman Probe/PCR and glow/udg pcr/Th UDG DOE/06 Arpil 23 Real time curve PI3/glow 10 april/NTC/timepointpcr S3/181541_OP_60_avg_peak.png"
plt.savefig(output_graph_file)

# Print a message indicating the successful export
print(f"Graph saved to {output_graph_file}")

# Display the graph
plt.show()

