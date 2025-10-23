# Data Directory

## Raw Data

### Old Faithful Geyser Dataset

**File**: `raw/old_faithful.csv`

**Source**: Classic dataset from the R datasets package, originally collected at Yellowstone National Park.

**Description**: Waiting time (in minutes) between eruptions of the Old Faithful geyser. This is a well-known dataset that exhibits bimodal behavior, making it ideal for Gaussian mixture modeling.

**Size**: 272 observations

**Variables**:
- `waiting`: Waiting time to next eruption (minutes)

**Citation**: Azzalini, A. and Bowman, A. W. (1990). A look at some data on the Old Faithful geyser. Applied Statistics, 39, 357-365.

## Processed Data

Processed versions of the datasets (normalized, centered, etc.) are stored in `processed/` after running preprocessing scripts if needed.

## Usage

To run experiments on the Old Faithful dataset:

```bash
python -m scripts.run_experiments \
    --data-file data/raw/old_faithful.csv \
    --num-components 2 \
    --iters 2000 \
    --burn-in 500 \
    --output reports/figures
```

This will fit a 2-component Gaussian mixture to model the bimodal waiting time distribution.
