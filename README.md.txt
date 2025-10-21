# Heatmap-Based User Journey Dashboard

## Overview
Interactive dashboard to visualize user behavior (clicks, scrolls, hovers, and time-on-section) and correlate them with conversions. Useful for UX optimization and A/B testing.

## Features
- Heatmaps of clicks on different pages
- Scroll depth distribution per page
- Time on section vs conversion analysis
- Interactive page selection using Streamlit

## Tech Stack
- Python
- Pandas & NumPy (data processing)
- Matplotlib & Seaborn (visualizations)
- Streamlit (interactive dashboard)

## How to Run
1. Clone the repository or download the folder.
2. Install dependencies:

3. Run the dashboard:


4. Open the URL shown in the terminal in your browser (usually `http://localhost:8501`).

## Dataset
- `synthetic_events.csv` contains simulated user events.
- Columns include: 
  - `user_id` – unique identifier for each user  
  - `page_name` – the page where the event occurred  
  - `event_type` – type of event: click, scroll, or hover  
  - `click_x` & `click_y` – coordinates of click events  
  - `scroll_depth` – how far the user scrolled on the page (%)  
  - `time_on_section` – time spent on the section (seconds)  
  - `conversion` – whether the user converted (0 = no, 1 = yes)

## Screenshots

**Click Heatmap**  
![Click Heatmap](screenshots/click_heatmap.png)

**Scroll Depth Distribution**  
![Scroll Depth](screenshots/scroll_depth.png)

**Time on Section vs Conversion**  
![Time vs Conversion](screenshots/time_conversion.png)

