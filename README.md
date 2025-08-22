# DataVizProject2

Lake Michigan Shipwreck Explorer

Overview
--------
The Lake Michigan Shipwreck Explorer is an interactive Dash application that allows users to explore historical shipwrecks in Lake Michigan. This is built atop the same data from Project 1 but with all lakes included as part of the active dataset. Users can visualize shipwreck locations, vessel types, loss types, depths, and the timeline of wrecks through interactive charts and maps.

Features
--------
- Filters:
  - Vessel Type: Filter shipwrecks by vessel type, with an option to select “All.”
  - Loss Type: Filter by type of loss, with an option to select “All.”
  - Lake: Select which lakes to display (Lake Michigan selected by default).
  - Year Range Slider: Filter shipwrecks by year of loss.
- Charts:
  - Vessel Type Bar Chart: Number of shipwrecks by vessel type.
  - Loss Type Histogram: Distribution of shipwrecks by type of loss.
  - All charts use a consistent dark blue color for visual cohesion.
- Interactive Map: Displays shipwreck locations in Lake Michigan with depth-based color coding.

Installation
------------
1. Clone the repository:
   git clone https://github.com/tony-nielsen/DataVizProject2.git
   cd DataVizProject2

2. Install dependencies:
   pip install -r requirements.txt

3. Run the application:
   python app.py

4. Open your browser:
   Visit http://127.0.0.1:8050/ to interact with the app.

Files in the Repository
-----------------------
- app.py — Main Dash application script.
- MUPC_Shipwreck_Locations_2020_view_-5179339906037541070.csv — Dataset of historical shipwrecks for the state of Michigan.
- requirements.txt — Python dependencies needed to run the app.
- README.txt — Project documentation.

Notes & Considerations
---------------------
- Longitude values in the dataset have been corrected to ensure proper mapping (all Western Hemisphere values are negative).
- Depth is represented in feet, with the colorbar aligned so deeper shipwrecks appear darker.
- Default filters display lake Michigan, all vessel types, and all loss types.
- Users can hover over points on the map to view vessel details and depth.