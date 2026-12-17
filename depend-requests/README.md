# MovieList API example

## Requirements

Python 3.12, a personal [OMDb API key](https://www.omdbapi.com/apikey.aspx), and the one direct dependency in [requirements.txt](requirements.txt).

## Setup

From the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r depend-requests/requirements.txt
$env:OMDB_API_KEY = [System.Net.NetworkCredential]::new('', (Read-Host 'OMDb API key' -AsSecureString)).Password
.\.venv\Scripts\python.exe depend-requests/requests-MovieList.py "Raging Bull" "Goodfellas" --output (Join-Path $env:TEMP 'movie-list.csv')
Remove-Item Env:OMDB_API_KEY
```

The script writes a **new** UTF-8 CSV (choose a different filename if it already exists). It turns JSON into `Movie` objects, preserves fractional IMDb ratings, and leaves missing fields blank. Keep your own key; anyone cloning this repo supplies theirs. This demo does not require a `.env` file.

References: [OMDb API](https://www.omdbapi.com/), [Requests quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/), and [PowerShell environment variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables).
