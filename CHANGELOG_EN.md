# Changelog

All notable changes to the **FuzzyAttributes** plugin are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) and the project roughly follows Semantic Versioning (SemVer).

## [Unreleased]

---
## [3.0.1] – To be released

### Changed
- Enhanced the aggregation laboratory with support for five-digit asymmetric operators.
- Added dynamic updates to the explanatory panel according to the selected operator family.
- Displayed explanations of asymmetric codes before opening the code input dialog.
- Automatically restored the previous explanation when asymmetric code entry is cancelled.

## [3.0.1] – 2026-12-22

This version harmonizes the functions used by vector and raster aggregation.

### Changed
- Harmonized the mathematical functions used by vector and raster aggregation.
- Integrated the historical, enhanced, triangulated, and asymmetric operator families into raster processing.
- Retained the raster dialog with its five questions and five-digit operator coding.
- Preserved the existing raster mechanisms for handling dimensions, extents, alignment, and resampling.

## [3.0.0] – 2026-12-22 

This release brings a major evolution of the **Fuzzy Aggregation** module: a review of the historical functions, new variants, Delaunay triangulation, stronger mathematical validation, and a dedicated analysis and comparison laboratory.

### Added
- **Aggregator Laboratory** to explore and compare aggregation operators.
- Support in the laboratory for three operator families: historical functions, six special functions with their new implementations, and triangulated variants.
- Operator comparison with 2D and 3D visualizations, a difference map, and statistical indicators (maximum difference, mean difference, and RMSE).
- Operator properties and diagnostics, including anchor values, bounds, symmetry, and monotonicity.
- **New five-digit asymmetric code format**, defining five anchor values. The corner values at (0,0) and (1,1) are fixed to 0 and 1, respectively.
- Generation of variants using linear barycentric interpolation over a Delaunay triangulation.
- Analytical monotonicity validation on every triangle in the triangulation.

### Changed
- Reorganization and clarification of the aggregation-function families available in the dialogs and the laboratory.
- Extension of the asymmetric aggregation setup dialog with a fifth criterion, which is also used when generating the function.
- Preservation of the historical four-digit asymmetric format to maintain compatibility with existing codes.
- Preservation of historical functions and their behavior: new implementations and triangulated variants are provided separately.
- Addition of 44 triangulated variants for the historical functions to which this method applies.
- Improved laboratory layout: larger 3D surfaces, more readable charts, separate indicator panels, and a full-width difference map.
- Adaptation of the laboratory window to the available screen size. Scrolling is limited to the results panel when needed, while parameters and the Close button remain accessible.
- Extension of internationalization to laboratory text and new dialog elements (French, English, Spanish, and Portuguese).

### Validation and reliability
- Exhaustive analysis of all 3,125 five-digit asymmetric code combinations.
- Analytical checks of partial derivatives on each triangle to detect monotonicity violations with respect to either criterion.
- Rejection of codes that produce non-monotone functions: a function that fails validation must not be offered or used to run an aggregation.
- Verification of anchor values, interpolation continuity, and the [0,1] bounds.
- Triangulated functions use convex interpolation, keeping interpolated values within the range defined by the triangle vertices.

### Fixed
- Correction of incorrect behavior identified during the analysis of historical functions and their variants.
- Strengthened checks to ensure that a non-monotone code is rejected before an output layer is created.
- Improved handling of diagnostics and validation messages in aggregation dialogs.

---

## [2.1.0] - 2025-10-04

### Added
- **New raster modules:**
  - **FuzzyRaster** – applies fuzzy transformations to single-band raster values.
  - **Raster Aggregation** – performs fuzzy aggregation between two rasters using configurable aggregation functions.
  - **Classes → Fuzzy** – reclassifies a categorical raster using a CSV mapping table to produce fuzzy values.
- Automatic output raster naming (`fzy_...`) with overwrite or rename-on-conflict handling.
- `.fzy` metadata files associated with generated rasters.
- Full **Qt6 / PyQt6 / QGIS ≥ 3.38** support.
- Unified translation system (FR, EN, ES, PT).

### Changed
- Menus reorganized to group **Vector** and **Raster** fuzzy tools.
- Dialogs and execution logic harmonized across raster and vector processing tools.
- Modernized user interface with consistent controls across the three modules.

### Fixed
- Display issues related to the Qt6 adaptation.
- File-writing and relative-path handling on Windows/Linux.
- Code cleanup and removal of obsolete imports.

---

## [2.0.0] - 2025-09-16

### Added
- Compatibility with **Qt6** and **PyQt6**.
- Updated PyQt imports for Qt6.
- Adjustments for the Qt6 API (widgets, signals/slots).

### Changed
- Interface adapted to Qt6 conventions.

### Fixed
- Minor adjustments to avoid deprecation warnings.

---

## [1.4.0] - 2025-09-04

### Added
- Two symbology options for the output layer: graduated symbols or a color ramp.
- Added an “above and below” color ramp.
- Option to define a default symbology (GeoPackage or PostGIS).

---

## [1.3.1] - 2025-08-31

### Added
- Fuzzy transformation of text-coded attributes.

### Fixed
- Minor dialog fixes.

---

## [1.2.0] - 2025-08-26

### Added
- Support for **PostGIS** layers as input data.
- Validation of numeric parameters for fuzzy functions.
- Graduated symbology for output layers.

### Changed
- *Cancel* button renamed to *Close* in dialogs.
- Updated translations (FR, EN, ES, PT).

### Fixed
- Various display and internal logic fixes.

---

## [1.0.5] - 2025-08-27

### Added
- Default graduated symbology for the output layer.

---

## [1.0.2] - 2025-08-19

### Added
- Consistency checks for fuzzy aggregation functions:
  - Warning when an inconsistent combination is detected.
  - Option to confirm or cancel processing.

### Changed
- Improved stability and language compatibility.
- Updated translations (FR, EN, ES, PT).

### Fixed
- Fixed the `updateFunctionPreview()` call.

---

## [1.0.1] - 2025-08-13

### Fixed
- Fuzzy-function images now display correctly in all languages.
- Improved internal mapping for translation compatibility.

---

## [1.0.0] - 2025-08-10

### Added
- First release on the QGIS plugin repository.
- Conversion of numeric attributes into fuzzy values.
- Membership functions: increasing linear, decreasing linear, triangular, trapezoidal, sigmoid (S/Z), and Gaussian.
