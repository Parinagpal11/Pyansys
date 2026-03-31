# PyAnsys Geometry Test Automation Framework

A pytest-based regression and unit testing suite for 3D geometry APIs, targeting
boolean operations, coordinate transforms, and surface/solid modeling primitives —
modelled after the testing infrastructure used on the HyperLynx / PyAnsys-Geometry team.

## Tech Stack
- Python 3.11+
- pytest + pytest-cov
- PyAnsys-Geometry (mocked for CI; replace with real install for live tests)
- GitHub Actions CI (Ubuntu + Windows matrix)

## Setup

```bash
git clone https://github.com/Parinagpal11/pyansys-geometry-test-framework.git
cd pyansys-geometry-test-framework
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

## Run Tests

```bash
# All tests
pytest

# With coverage report
pytest --cov=src --cov-report=term-missing

# Only unit tests
pytest tests/unit/

# Only integration tests
pytest tests/integration/
```

## Project Structure

```
pyansys-geometry-test-framework/
├── src/
│   ├── geometry/
│   │   ├── primitives.py        # Point3D, Vector3D, Box, Sphere
│   │   ├── transforms.py        # Translation, Rotation, Scale
│   │   └── boolean_ops.py       # Union, Intersection, Difference
│   └── utils/
│       └── tolerance.py         # Floating-point comparison helpers
├── tests/
│   ├── unit/
│   │   ├── test_primitives.py
│   │   ├── test_transforms.py
│   │   └── test_boolean_ops.py
│   └── integration/
│       └── test_geometry_pipeline.py
├── .github/workflows/ci.yml
├── requirements.txt
├── .env.example
└── README.md
```

## CI
GitHub Actions runs the full suite on every push/PR across Ubuntu and Windows.
See `.github/workflows/ci.yml`.
