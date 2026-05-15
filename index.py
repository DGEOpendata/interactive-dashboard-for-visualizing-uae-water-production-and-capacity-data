python
from flask import Flask, render_template, request
import pandas as pd
import plotly.express as px
import json

app = Flask(__name__)

# Load the dataset
data_path = 'Water_Capacity_Production.csv'
data = pd.read_csv(data_path)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    # Filter data based on user input (mockup for demonstration)
    company_filter = request.args.get('company', default='All', type=str)
    if company_filter != 'All':
        filtered_data = data[data['Company Name'] == company_filter]
    else:
        filtered_data = data

    # Generate visualizations
    fig = px.bar(
        filtered_data, 
        x='Company Name', 
        y='Total Water Production (million cubic meters)', 
        title='Total Water Production by Company'
    )
    graphJSON = json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)

    return render_template('dashboard.html', graphJSON=graphJSON)

if __name__ == '__main__':
    app.run(debug=True)
