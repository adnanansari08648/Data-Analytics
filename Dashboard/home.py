import streamlit as st

st.title('Home Page')

st.markdown('## Welcome to my Page')      #first we run cd dashboard in terminal first we change directory to dashboard
st.markdown('<h5>Beautiful Flowers </h5>',
            unsafe_allow_html=True)           #then run on terminal streamlit run home.py 
image_url='https://images.pexels.com/photos/56866/garden-rose-red-pink-56866.jpeg'     #we copy any image url for use in bg 

st.markdown('<p> Daffodil </p>',unsafe_allow_html=True)     #unsafe allow html=true is for allowing the HTML Tags  #unsafe is use because streamlit don't allow html tags

st.markdown(f'<img src="{image_url}" style="margin-top:10px; border:solid black 4px;border-radius:20px">',unsafe_allow_html=True)       #this is for how you want your image show on your page
                                                            #border radius is for the curve of the image
                                                         