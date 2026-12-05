# Impact of pure-noise-features on predictive performance of Random Forest

[![Python package tests](https://github.com/sergezaugg/pure_noise_dashb/actions/workflows/st_smoke_test.yml/badge.svg)](https://github.com/sergezaugg/pure_noise_dashb/actions/workflows/st_smoke_test.yml)
![Python](https://img.shields.io/badge/python-3.12-blue)
[![GitHub tag](https://img.shields.io/github/v/tag/sergezaugg/pure_noise_dashb)](https://github.com/sergezaugg/pure_noise_dashb/tags)
![License](https://img.shields.io/badge/license-MIT-green)
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://pure-noise-features.streamlit.app/)

### Summary
* Interactive web-app to investigate how non-informative features impact Random Forest. 
* Explore different class distributions, numbers of non-informative features and hyper-parameters. 
* Define multiple custom distribution scenarios. 
* Run repeated Monte Carlo simulations and compare the accumulated results.

### Dependencies / Intallation
* Developed under Python 3.12
* First make a venv, then:
```
pip install -r requirements.txt
```

### Usage / Sample code
*  Start dashboard
```bash 
streamlit run stmain.py

```

### Project Structure
```text
pure_noise_dashb/
│
├── .github/           # GitHub workflows for CI
├── .streamlit/        # Streamlit configuration
│
├── app.py             # Main app's entry point
├── pages/             # App's pages
├── src/               # Reusable Python modules
├── pics/              # Images and visual assets
│
├── tests/              # Automated tests
├── docker/             # Docker configuration
├── requirements.txt    # Python dependencies
│
├── LICENSE             
├── .gitignore          
└── README.md           
```

### Credits
- Web-app concept, analytics and implementation by Serge Zaugg ([Pollito-ML](https://github.com/sergezaugg))

### License
[MIT © 2026 Serge Zaugg](LICENSE)

