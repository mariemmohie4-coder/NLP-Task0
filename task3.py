import numpy as np 
import streamlit as st 
import time

st.title('📐3D Vector Rotation App')
st.write('Rotate any 3D vector around X, Y, or Z axis.')

st.header('📈Input Vector [X, Y, Z]')
x= st.number_input('X component')
y= st.number_input('Y component')
z= st.number_input('Z component')

vector = np.array([x,y,z])

st.header('⚙️Rotation Settings')
axis = st.selectbox('Select Axis of Rotation', ['X', 'Y', 'Z'])
angle = st.slider('Rotation Angle (Degrees)', -180, 180, 45)

rad_angle = np.radians(angle)

if axis == 'X' :
    R = [[1,0,0] , [0,np.cos(rad_angle),-np.sin(rad_angle)] , [0,np.sin(rad_angle),np.cos(rad_angle)]]

elif axis == 'Y' :
    R = [ [np.cos(rad_angle),0,np.sin(rad_angle)], [0,1,0]  , [-np.sin(rad_angle),0,np.cos(rad_angle)]]
else :
    R = [ [np.cos(rad_angle),-np.sin(rad_angle),0]  , [np.sin(rad_angle),np.cos(rad_angle),0] , [0,0,1]]

rotated = np.dot(R , vector)

compute_btn = st.button("Compute") 
if compute_btn :
    with st.spinner():
        time.sleep(1)
        col1, col2 = st.columns(2)
        with col1:
         st.subheader("Original Vector")
         st.write(f"**[{vector[0]:.2f}, {vector[1]:.2f}, {vector[2]:.2f}]**")

        with col2:
         st.subheader("Rotated Vector")
         st.write(f"**[{rotated[0]:.2f}, {rotated[1]:.2f}, {rotated[2]:.2f}]**")



    
       
 
