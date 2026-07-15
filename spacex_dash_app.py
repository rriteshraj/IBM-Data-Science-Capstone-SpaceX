import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    "Launch Site":["CCAFS LC-40","KSC LC-39A","VAFB SLC-4E","CCAFS LC-40"],
    "Payload Mass (kg)":[2500,5300,4200,6100],
    "Class":[1,1,0,1]
})

app = dash.Dash(__name__)
app.layout = html.Div([
    html.H1("SpaceX Launch Records Dashboard"),
    dcc.Dropdown(["ALL"] + sorted(df["Launch Site"].unique()), "ALL", id="site"),
    dcc.Graph(id="success-pie"),
    dcc.Graph(figure=px.scatter(df, x="Payload Mass (kg)", y="Class",
                               color="Launch Site", title="Payload vs Launch Outcome"))
])

@app.callback(Output("success-pie","figure"), Input("site","value"))
def update_pie(site):
    d = df if site == "ALL" else df[df["Launch Site"] == site]
    counts = d["Class"].value_counts().rename(index={0:"Failure",1:"Success"})
    return px.pie(values=counts.values, names=counts.index, title="Launch Success Distribution")

if __name__ == "__main__":
    app.run(debug=True)
