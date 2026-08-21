import numpy as np 
import pandas as pd

data = np.random.rand(30,6)
df = pd.DataFrame(data)

print(df)

### q6b 

# Q6(b): Replace at least 20 random values with NaN
#
# Our DataFrame has:
# 30 rows × 6 columns = 180 total cells
#
# np.random.choice() selects 20 random cell positions.
# replace=False ensures that the same cell is not selected twice.
#
# The selected position is a single number (0–179).
# We convert it into a row and column:
#
#     row = pos // 6   → gives the row number
#     col = pos % 6    → gives the column number
#
# Example:
#     pos = 23
#     23 // 6 = 3  → row 3
#     23 % 6  = 5  → column 5
#
# Therefore:
#     df.iloc[3, 5] = np.nan
#     → makes the selected cell missing.
#
# Process:
# 180 cells → choose 20 unique random positions
#            → convert position to row + column
#            → replace those cells with NaN

positions = np.random.choice(30 * 6, 20, replace=False)

for pos in positions:
    row = pos // 6
    col = pos % 6
    df.iloc[row, col] = np.nan

print(df)