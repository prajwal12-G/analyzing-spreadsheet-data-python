import pandas as pd

data = {
    "Airline": [
        "Delta",
        "United",
        "Seaplane",
        "Emirates",
        "Air India",
        "Lufthansa",
        "Seaplane",
        "Indigo"
    ],
    "Aircraft": [
        "Boeing 737",
        "Airbus A320",
        "Cessna 208",
        "Airbus A380",
        "Boeing 787",
        "Airbus A350",
        "Twin Otter",
        "Airbus A320neo"
    ],
    "Passengers": [180, 165, 12, 500, 256, 310, 15, 186],
    "Distance": [950, 870, 120, 7200, 3200, 6800, 150, 1200]
}

df = pd.DataFrame(data)

df.to_excel("data/flights.xlsx", index=False)

print("Excel file created successfully!")