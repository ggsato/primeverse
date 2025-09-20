# 🌌 Primeverse

```
         .        *
     *       o
         o        *
   o   PRIMEVERSE   o
         *    o
     o       *
         *
```

**Primeverse — Structured Chaos**  
*Folding chaos into a universe of primes.*

---

## 🔑 Core Library

The **Primeverse core** treats primes as first-class citizens.  
Every integer can be folded into a compact representation over prime exponents.  

- Fast prime generation & primality testing  
- Factorization (trial division → Pollard’s Rho → future QS/ECPP)  
- Multiplicative functions: φ, τ, σ, μ, λ, …  
- Streams: primes, squarefree, B-smooth numbers  
- Clean Python API with optional Rust speed-ups  

```python
import primeverse as pv

n = pv.int(840)
n.factor()     # {2:3, 3:1, 5:1, 7:1}
n.phi()        # 192
pv.is_prime(2_147_483_647)  # True
```

---

## 🎓 Visualization (optional)

Install with:

```bash
pip install primeverse[viz]
```

Features:

- Ulam spiral, Gaussian primes, prime gap plots  
- Progressive rendering for large datasets  
- Notebook-friendly (`matplotlib`, `plotly`)  

```python
from primeverse.viz import ulam_spiral
fig = ulam_spiral(n=100_000)
fig.show()
```

Great for **education**, **exploration**, and **teaching structured chaos**.

---

## 🧩 Extensions (optional)

Primeverse is designed to be a **base layer** for other fields where integers matter:

- **Optimization**: prime lattices, coprime sampling, ILP/MIP warm starts  
- **Cryptography**: large prime generation with proofs  
- **Generative art / music**: rhythms and visuals from prime gaps  
- **Mathematical education**: interactive notebooks for students

Install extensions separately, e.g.:

```bash
pip install primeverse[opt]
```

---

## 🚀 Philosophy

Primeverse is more than a number theory library.  
It is a **playground of Structured Chaos**:

- **Chaos**: primes appear scattered and unpredictable  
- **Structure**: every integer unfolds uniquely into primes  
- **Exploration**: visualizations and applications reveal hidden patterns  

---

## 📦 Project Structure

```
primeverse/                 # namespace (no __init__.py needed; PEP 420)
  core/
    primeverse/
      __init__.py
      primes.py
      nt.py
      rand.py
  vis/
    primeverse/
      viz/
        __init__.py
        ulam.py
        gaussian.py
  ext/
    primeverse/
      ext/
        __init__.py
        opt.py
        crypto.py
examples/
  notebooks/         # Jupyter demos for viz + education
tests/
```

---

## Installation

```
# 1) Checkout or unzip the repo
cd primeverse

# 2) Create & activate a virtualenv
python3 -m venv .venv
source .venv/bin/activate           # (Windows PowerShell: .\.venv\Scripts\Activate.ps1)

# 3) Install Primeverse with extras (quote the brackets in zsh!)
python -m pip install -U pip
python -m pip install -e '.[viz,dev]'    # viz: matplotlib/plotly, dev: jupyterlab/pytest/ruff

# 4) Register this venv as a Jupyter kernel (so notebooks use the same interpreter)
python -m ipykernel install --user --name primeverse-venv --display-name "Primeverse (venv)"

# 5) Quick smoke test (same interpreter)
python - <<'PY'
import primeverse as pv
print("is_prime:", pv.is_prime(2_147_483_647))
print("factor(840):", pv.factor(840))
print("phi(840):", pv.phi(840))
PY

# 6) Run tests (pytest.ini already points to src/)
pytest -q

# 7) Open notebooks
jupyter lab examples/notebooks
# In JupyterLab, pick the kernel: "Primeverse (venv)" (top-right of the UI)
```

---

## 📘 License & Contribution

- Open-source (license TBD)  
- Contributions welcome: add functions, improve factorization, build new visualizations  
- Philosophy: **keep it simple, keep it prime**  

---
