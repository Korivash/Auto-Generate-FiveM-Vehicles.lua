# Auto-Generate FiveM Vehicles.lua

## Overview
This Python script scans all vehicle-related meta files in a FiveM server and generates a structured `vehicles.lua` file. It extracts **model names, brands, categories, and hashes** to ensure all vehicles are properly configured for your server.

## Features
✔ Automatically detects all `vehicles.meta` files in your FiveM `[vehicles]` resource folder.  
✔ Extracts vehicle **names, brands, categories, model hashes** and assigns a default price (20000) and shop (`pdm`).  
✔ Outputs a clean and formatted **`vehicles.lua`** file.  
✔ Customizable **price values**, **categories**, and **shop locations**.  

## Requirements
- Python 3.7+

## Installation
1. **Clone the repository:**
   ```sh
   git clone https://github.com/Korivash/Auto-Generate-FiveM-Vehicles.lua.git
   cd Auto-Generate-FiveM-Vehicles.lua
   ```
2. No third-party packages are needed: the script only uses the Python standard library.

## Usage
1. Open `main.py` and set `FIVEM_VEHICLES_PATH` to your server's vehicles resource folder, for example:
   ```python
   FIVEM_VEHICLES_PATH = r"C:\FXServer\resources\[vehicles]"
   ```
2. Run the script:
   ```sh
   python main.py
   ```
3. The generated `vehicles.lua` is written into that same folder. Copy the entries into your framework's shared vehicles file (for QBCore: `qb-core/shared/vehicles.lua`).

Unknown vehicle classes fall back to the `super` category; edit `CATEGORY_MAP` in `main.py` to change the mapping.
