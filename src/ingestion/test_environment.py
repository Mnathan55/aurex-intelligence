import pandas as pd
import numpy as np

# Sample financial dataset
data = {
    "Company": ["Apple", "Microsoft", "NVIDIA"],
    "Revenue_Billion": [391.0, 245.1, 130.5],
    "Net_Income_Billion": [93.7, 88.1, 72.9]
}

df = pd.DataFrame(data)

print("AUREX - Financial Data Intelligence Engine")
print("------------------------------------------")
print(df)

print("\nAverage Revenue:", np.mean(df["Revenue_Billion"]))
