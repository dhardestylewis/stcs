# STCS 6701 Probabilistic Machine Learning – Homework 1

This repository contains a complete implementation of **fixed-variance Gaussian mixture models (Setting S1)** with both **blocked and collapsed Gibbs samplers**, comprehensive tests, experiments, and a Track A report using the Old Faithful geyser dataset.

## Key Features

- **Complete implementations** of blocked and collapsed Gibbs samplers for fixed-variance GMMs
- **Comprehensive test suite** with 40+ unit, integration, and regression tests
- **Rich diagnostics** including trace plots, ACF, ESS, and convergence assessments
- **Real data analysis** on the classic Old Faithful geyser dataset
- **Publication-ready LaTeX report** following all Track A requirements (sections i–vii)
- **Fully reproducible** experiments with explicit RNG seeding

## Quick Start

Already have Python and LaTeX installed? Jump to [Running Experiments](#running-experiments).

New to the project? See [Installation](#installation) below.

## Repository Structure

```
probml-assgn1/
├── src/probml_hw/          # Core Python package
│   ├── config.py           # Model configuration dataclass
│   ├── data.py             # SyntheticMixture data generator
│   ├── gmm_blocked.py      # Blocked Gibbs sampler
│   ├── gmm_collapsed.py    # Collapsed Gibbs sampler
│   └── diagnostics.py      # Diagnostic utilities (ACF, ESS, etc.)
├── scripts/
│   └── run_experiments.py  # Main experiment runner with plotting
├── tests/                  # Comprehensive test suite
│   ├── test_conditionals.py    # Conditional probability tests
│   ├── test_samplers.py        # Integration tests
│   ├── test_reproducibility.py # Regression tests
│   └── test_data.py            # Data generation tests
├── data/
│   ├── raw/                # Raw datasets (Old Faithful, etc.)
│   └── processed/          # Preprocessed data (if needed)
├── figures/                # Generated diagnostic plots
├── reports/
│   ├── figures/            # Figures for LaTeX report
│   └── latex/template/
│       ├── report.tex      # Complete Track A report
│       └── preamble.tex    # LaTeX preamble
└── requirements.txt        # Python dependencies
```

## Installation

### Prerequisites

- **Python 3.8+** (recommended: Python 3.10 or 3.11)
- **LaTeX distribution** for compiling the report (MiKTeX for Windows, TeX Live for Linux/Mac)

### Step 1: Install Python

<details>
<summary><b>Windows Installation</b></summary>

**Option A: Using Windows Package Manager (Recommended)**

Open PowerShell as Administrator and run:
```powershell
winget install Python.Python.3.11
```

**Option B: Manual Download**
1. Go to https://www.python.org/downloads/
2. Download **Python 3.11.x** (or 3.10.x, 3.12.x)
3. Run the installer
4. ⚠️ **IMPORTANT**: Check "Add Python to PATH" during installation
5. Click "Install Now"

**Verify Installation**

After installation, open a NEW command prompt or Git Bash and run:
```bash
python --version  # Should show: Python 3.11.x
pip --version     # Should show: pip 23.x.x
```

If it doesn't work, close and reopen your terminal (PATH needs to refresh).

</details>

<details>
<summary><b>Linux/Mac Installation</b></summary>

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3.11 python3.11-venv python3-pip
```

**Mac (using Homebrew):**
```bash
brew install python@3.11
```

**Verify:**
```bash
python3 --version
pip3 --version
```

</details>

### Step 2: Install Python Dependencies

```bash
cd probml-assgn1

# Create virtual environment
python -m venv venv

# Activate it (Git Bash / Linux / Mac)
source venv/Scripts/activate  # Windows Git Bash
# source venv/bin/activate    # Linux/Mac

# Or activate it (Windows PowerShell)
# venv\Scripts\Activate.ps1

# Or activate it (Windows cmd)
# venv\Scripts\activate.bat

# Install dependencies
pip install -r requirements.txt
```

You should see output like:
```
Collecting numpy>=1.26
Downloading numpy-1.26.x...
Successfully installed numpy-1.26.x scipy-1.11.x matplotlib-3.8.x pandas-2.1.x pytest-7.4.x
```

**Dependencies:**
- `numpy>=1.26` – Numerical computing
- `scipy>=1.11` – Statistical functions
- `matplotlib>=3.8` – Plotting
- `pandas>=2.1` – Data manipulation
- `pytest>=7.4` – Testing framework

### Step 3: Install LaTeX

<details>
<summary><b>Windows - MiKTeX (Recommended)</b></summary>

1. Go to https://miktex.org/download
2. Download **MiKTeX Installer** (Basic MiKTeX 64-bit)
3. Run the installer
4. Choose **"Install missing packages on-the-fly: Yes"**
5. Complete installation

**Verify Installation:**
```bash
pdflatex --version  # Should show: pdfTeX 3.x...
```

**If `pdflatex` is not found**, add MiKTeX to PATH:

On this machine, MiKTeX binaries are at:
```
C:\Users\dhl\AppData\Local\Programs\MiKTeX\miktex\bin\x64
```

**Quick fix (PowerShell - temporary for current session):**
```powershell
$env:Path += ';C:\Users\dhl\AppData\Local\Programs\MiKTeX\miktex\bin\x64'
```

**Permanent fix (PowerShell - persists across sessions):**
```powershell
[Environment]::SetEnvironmentVariable('Path', ([Environment]::GetEnvironmentVariable('Path','User') + ';C:\Users\dhl\AppData\Local\Programs\MiKTeX\miktex\bin\x64'), 'User')
```

After updating PATH, open a NEW terminal and verify:
```powershell
pdflatex --version
```

**Automated Script (Recommended):**

The repo includes `scripts/add_miktex_path.ps1`:

```powershell
# Add to user PATH (no admin required)
.\scripts\add_miktex_path.ps1

# Or add to system PATH (requires admin)
.\scripts\add_miktex_path.ps1 -Scope Machine

# Dry-run (see what would happen)
.\scripts\add_miktex_path.ps1 -WhatIf
```

</details>

<details>
<summary><b>Windows - TeX Live (Alternative, ~4 GB)</b></summary>

1. Go to https://www.tug.org/texlive/acquire-netinstall.html
2. Download `install-tl-windows.exe`
3. Run the installer
4. Choose **"Full scheme"** or **"Basic scheme"**
5. Installation takes 30-60 minutes

**Verify:**
```bash
pdflatex --version
```

</details>

<details>
<summary><b>Linux - TeX Live</b></summary>

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install texlive-latex-base texlive-latex-extra texlive-fonts-recommended
```

**Fedora:**
```bash
sudo dnf install texlive-scheme-basic
```

**Verify:**
```bash
pdflatex --version
```

</details>

<details>
<summary><b>Mac - MacTeX</b></summary>

1. Go to https://www.tug.org/mactex/
2. Download MacTeX.pkg (~4 GB)
3. Run the installer

**Or using Homebrew:**
```bash
brew install --cask mactex
```

**Verify:**
```bash
pdflatex --version
```

</details>

### Verification Checklist

After installation, verify everything works:

```bash
# 1. Python installed
python --version  # Should show Python 3.x

# 2. Dependencies installed
python -c "import numpy, scipy, matplotlib, pandas, pytest; print('All imports OK')"

# 3. LaTeX installed
pdflatex --version  # Should show pdfTeX

# 4. Can run tests
pytest tests/test_data.py -v  # Quick test, ~2 seconds

# 5. Can compile report
cd reports/latex/template && pdflatex report.tex
```

If all steps work, you're ready to go!

## Running Experiments

### Quick Start: Synthetic Data

Generate synthetic data and run both samplers with default settings:

```bash
python -m scripts.run_experiments \
    --iters 1000 \
    --burn-in 200 \
    --output figures
```

This will:
1. Generate 300 synthetic observations from a 3-component mixture
2. Run blocked and collapsed Gibbs samplers for 1000 iterations (200 burn-in)
3. Save diagnostic plots and summary statistics to `figures/`

### Run on Real Data (Old Faithful)

Fit a 2-component mixture to the Old Faithful geyser dataset:

```bash
python -m scripts.run_experiments \
    --data-file data/raw/old_faithful.csv \
    --num-components 2 \
    --iters 2000 \
    --burn-in 500 \
    --output reports/figures \
    --prior-mean 70 \
    --prior-var 100
```

### Command-Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `--output` | Output directory for results | `figures/` |
| `--seed` | Random seed for reproducibility | `1` |
| `--iters` | Total number of MCMC iterations | `1000` |
| `--burn-in` | Number of burn-in iterations to discard | `200` |
| `--n-samples` | Number of synthetic data points | `300` |
| `--num-components` | Number of mixture components (K) | `3` |
| `--true-means` | True component means (for synthetic data) | Evenly spaced |
| `--true-vars` | True component variances (for synthetic data) | `0.5` for all |
| `--prior-mean` | Prior mean for component means | `0.0` |
| `--prior-var` | Prior variance for component means | `4.0` |
| `--data-file` | Path to real data CSV (overrides synthetic) | `None` |

### Interpreting Output

After running, the output directory will contain:

**Trace files:**
- `blocked_traces.npz` – NumPy archive with assignments and means traces
- `collapsed_traces.npz` – Collapsed sampler traces (assignments only; means reconstructed)
- `data.npy` – The observed data used in the experiment

**Diagnostic plots:**
- `blocked_means_trace.png` – Trace plot for component means (blocked)
- `collapsed_means_trace.png` – Trace plot for component means (collapsed)
- `blocked_counts_trace.png` – Cluster size evolution (blocked)
- `collapsed_counts_trace.png` – Cluster size evolution (collapsed)
- `blocked_means_acf.png` – Autocorrelation function (blocked)
- `collapsed_means_acf.png` – Autocorrelation function (collapsed)
- `blocked_clustering.png` – Final clustering visualization (blocked)
- `collapsed_clustering.png` – Final clustering visualization (collapsed)
- `comparison_mean0.png` – Side-by-side comparison of first component mean
- `comparison_count0.png` – Side-by-side comparison of first component size

**Summary statistics:**
- `summary_statistics.csv` – Posterior means and std deviations for all components

## Running Tests

### Run Full Test Suite

```bash
pytest -v tests/
```

Expected output:
```
tests/test_conditionals.py::TestBlockedConditionals::test_assignment_probabilities_sum_to_one PASSED
tests/test_conditionals.py::TestBlockedConditionals::test_assignment_favors_closest_mean PASSED
tests/test_conditionals.py::TestBlockedConditionals::test_mean_posterior_analytical PASSED
...
tests/test_reproducibility.py::TestCrossMethodReproducibility::test_both_methods_give_similar_posterior_means PASSED

============================== 40 passed in 12.34s ==============================
```

### Run Specific Test Modules

```bash
# Test conditional probability computations
pytest -v tests/test_conditionals.py

# Test sampler integration
pytest -v tests/test_samplers.py

# Test reproducibility
pytest -v tests/test_reproducibility.py

# Test data generation
pytest -v tests/test_data.py
```

### Test Coverage

The test suite includes:
- **Conditional probability tests**: Validate blocked/collapsed label updates and mean updates against analytical formulas
- **Integration tests**: Verify samplers converge on well-separated synthetic data
- **Reproducibility tests**: Ensure fixed seeds produce identical traces
- **Edge case tests**: Empty clusters, numerical stability, single-component mixtures

## Compiling the LaTeX Report

### Quick Compilation

```bash
cd reports/latex/template

# Run once (or twice for cross-references)
pdflatex -interaction=nonstopmode report.tex
pdflatex -interaction=nonstopmode report.tex
```

The compiled PDF will be `report.pdf` in `reports/latex/template/`.

### Full Compilation (Windows)

**Using Command Prompt:**
```cmd
cd /d c:\Users\dhl\data\probml-assgn1\reports\latex\template
pdflatex -interaction=nonstopmode report.tex
```

**Using PowerShell:**
```powershell
Set-Location c:\Users\dhl\data\probml-assgn1\reports\latex\template
pdflatex -interaction=nonstopmode report.tex
```

**One-line command:**
```bash
cd /d c:\Users\dhl\data\probml-assgn1\reports\latex\template && pdflatex -interaction=nonstopmode report.tex
```

### Report Contents

The report (`report.tex`) includes all seven required sections for Track A:

1. **Introduction** – Motivation for GMMs and the Old Faithful problem
2. **Model** – Generative process, graphical model, hyperparameter choices
3. **Inference** – Blocked vs collapsed Gibbs derivations and implementation notes
4. **Data & Setup** – Dataset description, model selection, MCMC configuration
5. **Results** – Posterior summaries, clustering visualizations, model fit
6. **Diagnostics** – Trace plots, ACF, ESS, convergence assessment
7. **Discussion** – Interpretation, sampler comparison, assumptions, future work

The report is 4 pages (main text, excluding figures and appendix) and follows rigorous mathematical writing standards.

### Troubleshooting

**Missing graphical models?**

The report includes graphical models that need to be generated from DOT files:

```bash
cd reports/figures

# Generate Q1 model (fixed variances)
dot -Tpng q1_graphical_model.dot -o q1_graphical_model.png

# Generate Q2 model (learned weights & variances)
dot -Tpng q2_graphical_model.dot -o q2_graphical_model.png
```

**pdflatex not found?**

See [Step 3: Install LaTeX](#step-3-install-latex) above for PATH setup instructions.

## Regenerating Figures for the Report

To regenerate all figures referenced in the LaTeX report:

```bash
# Run experiments with output to reports/figures/
python -m scripts.run_experiments \
    --data-file data/raw/old_faithful.csv \
    --num-components 2 \
    --iters 2000 \
    --burn-in 500 \
    --output reports/figures \
    --seed 42

# Recompile the report
cd reports/latex/template
pdflatex report.tex
pdflatex report.tex
```

All figures in `reports/figures/` will be automatically included in the compiled PDF.

## Implementation Details

### Numerical Stability

Both samplers use **log-space computations** for all likelihood evaluations to prevent numerical overflow/underflow:

```python
log_probs = ... # Compute log probabilities
max_log_prob = np.max(log_probs)
probs = np.exp(log_probs - max_log_prob)  # Log-sum-exp trick
probs = probs / probs.sum()
```

### Reproducibility

All randomness is controlled via explicit RNG seeding:

```python
rng = np.random.default_rng(seed)
sampler.run(data, num_iters=1000, rng=rng)
```

This ensures **bitwise identical** results across runs with the same seed.

### Efficiency

- **Vectorized NumPy operations** throughout (no Python loops over data)
- **Incremental sufficient statistics** in collapsed sampler (avoid recomputation)
- **Minimal memory footprint**: only assignments and means stored in traces

## Theoretical Background

### Fixed-Variance GMM (Setting S1)

**Model:**
```
z_i | K ~ Categorical(1/K, ..., 1/K)
μ_k ~ N(m0, τ0²)
x_i | (z_i = k, μ_k) ~ N(μ_k, σ_k²)  [σ_k² fixed]
```

**Blocked Gibbs:**
1. Sample z_i | x_i, μ_{1:K} ~ Categorical(π) where π_k ∝ N(x_i | μ_k, σ_k²)
2. Sample μ_k | x_{1:N}, z_{1:N} ~ N(m_k^post, (τ_k^post)²)

**Collapsed Gibbs:**
1. Integrate out μ_{1:K} to get p(x_{1:N} | z_{1:N}) (cluster-factorized marginal)
2. Sample z_i | x_{1:N}, z_{-i} using posterior predictive p(x_i | D_{k,-i})

### Key Advantages of Collapsed Gibbs

1. **Rao-Blackwellization**: Lower variance in label updates
2. **Faster mixing**: Higher effective sample size (ESS)
3. **Simpler state space**: No explicit μ_k samples needed

See Question 1 parts (a)–(d) in the homework for full derivations.

## Documentation

### Mathematical Style Guide

The LaTeX report follows rigorous mathematical writing standards. See [docs/STYLE_GUIDE.md](docs/STYLE_GUIDE.md) for:
- How to structure proofs and lemmas
- Equation numbering and justification standards
- Symbol definition requirements
- External citation formatting
- Common pitfalls to avoid

This guide consolidates 900+ lines of mathematical writing best practices used throughout the project.

### Project Structure

See the [Repository Structure](#repository-structure) section above for a complete overview of the codebase organization.

## Troubleshooting

### Import Errors

If you encounter `ModuleNotFoundError: No module named 'probml_hw'`:

```bash
# Ensure you're in the repository root
cd probml-assgn1

# Make sure virtual environment is activated
source venv/Scripts/activate  # Windows Git Bash
# source venv/bin/activate    # Linux/Mac

# Reinstall dependencies if needed
pip install -r requirements.txt

# Run as a module (not a script)
python -m scripts.run_experiments ...
```

### Python Not Found

**Windows:**
- Try `python3` or `py` instead of `python`
- Verify Python is in PATH: `echo $PATH | grep -i python`
- Reinstall Python and check "Add Python to PATH" option

**Linux/Mac:**
- Use `python3` and `pip3` instead of `python` and `pip`
- Check installation: `which python3`

### LaTeX Compilation Errors

**Missing packages:**

MiKTeX should auto-install missing packages. If not:
```bash
# MiKTeX
mpm --install=<package-name>

# TeX Live
tlmgr install <package-name>
```

Common packages used:
- graphicx, float (images)
- amsmath, amsfonts (mathematics)
- newtxtext, newtxmath (fonts)
- natbib (bibliography)

**pdflatex not found:**
- See [Step 3: Install LaTeX](#step-3-install-latex) for PATH setup
- Try using full path: `C:\Users\dhl\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe`

### Test Failures

If tests fail due to numerical precision:
- This is expected on some systems (floating-point differences)
- Check that failures are small (< 1e-6 relative error)
- Ensure you're using numpy>=1.26 and scipy>=1.11

### Experiments Take Too Long

Reduce iterations for faster runs:
```bash
python -m scripts.run_experiments --iters 500 --burn-in 100
```

You'll still get valid results, just less smooth traces.

## Citation

If you use this code, please cite:

```bibtex
@misc{probml-hw1-2025,
  author = {[Your Name]},
  title = {Fixed-Variance Gaussian Mixture Models: Blocked vs Collapsed Gibbs Samplers},
  year = {2025},
  howpublished = {STCS 6701 Homework 1},
}
```

## License

This code is provided for educational purposes as part of STCS 6701. All rights reserved.

## Contact

For questions or issues, please contact the course staff or open an issue in the repository.
