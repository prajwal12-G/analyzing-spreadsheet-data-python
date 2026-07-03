from src.load_data import load_excel
from src.analysis import dataset_info
from src.analysis import filter_seaplanes
from src.analysis import statistics
from src.export import export_excel

import matplotlib.pyplot as plt

# Load spreadsheet
df = load_excel("data/flights.xlsx")

# Display information
dataset_info(df)

# Calculate statistics
statistics(df)

# Create visualization
df.groupby("Airline")["Passengers"].mean().plot(kind="bar")

plt.title("Average Passengers by Airline")
plt.xlabel("Airline")
plt.ylabel("Average Passengers")
plt.tight_layout()

plt.savefig("images/output.png")
plt.show()

# Filter data
df_seaplane = filter_seaplanes(df)

# Export filtered data
export_excel(df_seaplane, "data/seaplane.xlsx")

print("Spreadsheet exported successfully!")