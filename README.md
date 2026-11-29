# Research Internship — Department of Stellar Astrophysics

Python scripts built during a research internship at the **Department of Stellar Astrophysics (University of Alicante, Mar–May 2026)** to turn raw multi-epoch `.fits` stellar spectra into clean catalogs for **TopCat**, **Aladin**, and **Astro+**.

## Scripts

- **`generar_catalogo.py` — FITS Parsing & SNR Estimation**
  - Separates blue (`ccd1`) and red (`ccd2`) CCD bands and parses star ID, field, fiber, coordinates (`MEANRA`, `MEANDEC`), date, and exposure from FITS headers (`Astropy`).
  - Estimates continuum $\mathrm{SNR} = \mu / \sigma$ over a central 200-pixel window (`NumPy`) to avoid CCD edge degradation.
  - Exports `catalogo_estrellas_general.csv`.
- **`depurar_catalogo.py` — Multi-Epoch Deduplication**
  - Groups repeated observations per star (`Pandas`) and selects the highest-SNR spectrum independently for the blue and red channels.
  - Exports `catalogo_estrellas_depurado.csv`.

## Tech Stack

`Python` · `Astropy` · `NumPy` · `Pandas`
