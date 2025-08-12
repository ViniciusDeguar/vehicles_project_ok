import pandas as pd
import plotly.express as px
import streamlit as st

st.header("Dashboard de Veículos")

df = pd.read_csv('data/vehicles.csv')

hist_button = st.button('Criar histograma de quilometragem')

if hist_button:
    st.write('Criando um histograma da quilometragem dos veículos')
    fig_hist = px.histogram(df, x='odometer', nbins=30, title='Histograma da Quilometragem')
    st.plotly_chart(fig_hist, use_container_width=True)
scatter_button = st.button('Criar gráfico de dispersão Preço vs Quilometragem')

if scatter_button:
    st.write('Criando um gráfico de dispersão do preço em função da quilometragem')
    fig_scatter = px.scatter(df, x='odometer', y='price',
                             title='Preço vs Quilometragem',
                             labels={'odometer': 'Quilometragem', 'price': 'Preço'})
    st.plotly_chart(fig_scatter, use_container_width=True)