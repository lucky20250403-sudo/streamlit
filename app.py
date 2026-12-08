# -*- coding: utf-8 -*-
# -*- coding: utf-8 -*-

import streamlit as st
import numpy as np
import pandas as pd

st.title("Web App")
st.write("**我们中午去吃汉堡王！！还要吃一个冰淇淋！**")

answer = st.button('还想吃一个芝士蛋糕')

if answer == True:
     st.write('芝士蛋糕不可以！')
else:
     st.write('Goodbye')
    
data = {
    'lat': np.random.randn(100) / 100 + 35.68,
    'lon': np.random.randn(100) / 100 + 139.75,
}
map_data = pd.DataFrame(data)
# 地図に散布図を描く
st.map(map_data)
from PIL import Image
image = Image.open('dog.jpg')
st.image(image,width=400)
