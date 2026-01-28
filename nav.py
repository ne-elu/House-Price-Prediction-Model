import streamlit as st

pg=st.navigation([st.Page('Analysis_price.py',title='🏡 House Price Prediction (ML + ANN)'),
                 st.Page('predictHousePrice.py',title='House Price Prediction')])

pg.run()