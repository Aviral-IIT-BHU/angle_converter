import streamlit as st
import math

st.title("Trigonometric Function Calculator")

# Input angle
angle_deg = st.number_input("Enter angle in degrees:", value=0.0)
angle_rad = math.radians(angle_deg)  # convert to radians

st.write(f"### Angle: {angle_deg}°  ({angle_rad:.4f} radians)")

# Compute basic trig values
sin_val = math.sin(angle_rad)
cos_val = math.cos(angle_rad)

# Handle tan separately to avoid division errors
try:
    tan_val = math.tan(angle_rad)
except:
    tan_val = float('nan')

# Reciprocal functions (handle undefined values)
csc_val = 1 / sin_val if sin_val != 0 else "Undefined"
sec_val = 1 / cos_val if cos_val != 0 else "Undefined"
cot_val = 1 / tan_val if tan_val != 0 else "Undefined"

# Display results
st.write("## Trigonometric Values")
st.write(f"**sin(θ)**  = {sin_val}")
st.write(f"**cos(θ)**  = {cos_val}")
st.write(f"**tan(θ)**  = {tan_val}")

st.write("## Reciprocal Functions")
st.write(f"**csc(θ)**  = {csc_val}")
st.write(f"**sec(θ)**  = {sec_val}")
st.write(f"**cot(θ)**  = {cot_val}")



