markdown
# Interactive Dashboard for Visualizing UAE Water Production and Capacity Data

## Overview
This repository contains a Flask application for an interactive web dashboard that visualizes the 'Water Production and Capacity Data of UAE Power Companies (2025)' dataset. The dashboard aims to make the dataset more accessible and actionable for a diverse audience, including policymakers, researchers, and the general public.

## Features
- Interactive bar charts for water production by company
- Real-time filtering based on company selection
- Multi-language support (English and Arabic)
- CSV data compatibility
- Cloud-hosted for global accessibility

## Prerequisites
- Python 3.7 or later
- pip (Python package installer)
  
## Installation
1. Clone this repository:
   bash
   git clone https://github.com/your-repo-name/uae-water-dashboard.git
   cd uae-water-dashboard
   
2. Install the required Python packages:
   bash
   pip install -r requirements.txt
   
3. Place the dataset file (`Water_Capacity_Production.csv`) in the root directory of the project.

## Running the Application
1. Run the Flask application:
   bash
   python app.py
   
2. Open your web browser and navigate to `http://127.0.0.1:5000/` to access the dashboard.

## Usage
- Use the dropdown menu on the dashboard to filter the data by company.
- View interactive bar charts visualizing water production data.
- Export the filtered data as a CSV file for further analysis.

## Data Sources
The dataset used in this application is based on the 'Water Production and Capacity Data of UAE Power Companies (2025)' provided by UAE power regulatory authorities.

## Contributing
We welcome contributions! If you have suggestions or would like to report an issue, please open an issue or pull request on this GitHub repository.

## License
This project is licensed under the Open Data License. For more details, refer to the LICENSE file.

## Contact
For any queries, please contact [support@abudhabidata.gov.ae](mailto:support@abudhabidata.gov.ae).
