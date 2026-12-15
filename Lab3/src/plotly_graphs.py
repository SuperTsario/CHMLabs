import plotly.graph_objects as go
import numpy as np
import pandas as pd
iris = pd.read_csv(r"..\out\data\iris.csv")

num_cols = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
matrix = iris[num_cols].corr(method="pearson")

corr_matrix = go.Figure()

corr_matrix.add_trace(
    go.Heatmap(
        z=matrix.to_numpy(),
        x=list(matrix.columns),              
        y=list(matrix.index),                
        zmin=-1, zmax=1,                     
        colorscale="coolwarm",                   
        text=np.round(matrix.to_numpy(), 2), 
        texttemplate="%{text}",              
        colorbar=dict(title="r"),
    )
)

corr_matrix.update_layout(
    title="Матрица корреляций Пирсона",
    xaxis_title="Признак",
    yaxis_title="Признак",
    width=600,
    height=550,
)

corr_matrix.write_html(r"..\out\3.6_heatmap.html", include_plotlyjs=True)

scat_plot = go.Figure()

for name, group in iris.groupby("species"):
    scat_plot.add_trace(
        go.Scatter(
            x=group["petal_length"],
            y=group["petal_width"],    
            mode="markers",            
            name=name,                 
            marker=dict(
                size=7,
                opacity=0.75,
                line=dict(width=0.5, color="white"),
            ),
        )
    )

scat_plot.update_layout(
    title="Длина лепестка и ширина лепестка",
    xaxis_title="Длина лепестка, см",
    yaxis_title="Ширина лепестка, см",
    legend_title="Виды",
    width=750,
    height=550,
)

scat_plot.write_html(r"..\out\3.5_scatter.html", include_plotlyjs=True)