import streamlit as st
import qrcode
from PIL import Image

#page title
st.title("QR Code Generator")
data = st.text_input("Enter URL")
if st.button("Generate QR"):
  if data:
    qr = qrcode.make(data)
    qr.save("qr.png")

    img = Image.open("qr.png")
    st.image(img, caption = "Generated QR Code")

    with open("qr.png", "rb") as f:
      st.download_button("Download Qr", f, file_name = "qr.png")
  else:
    st.warning("Please enter some text")
