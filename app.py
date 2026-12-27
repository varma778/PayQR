
import streamlit as st
import qrcode
from io import BytesIO


def generate_upi_qr(upi_id, amount=""):

    upi_url = f"upi://pay?pa={upi_id}&cu=INR"

    if amount.strip():
        upi_url += f"&am={amount.strip()}"

    # Generate QR image
    qr_image = qrcode.make(upi_url)

    # Convert image to bytes
    image_buffer = BytesIO()
    qr_image.save(image_buffer, format="PNG")

    # Return dictionary instead of unpacking values
    return {
        "image": image_buffer.getvalue(),
        "upi_url": upi_url
    }


# Application UI
st.title("💰 PayQR")
st.write("Generate your UPI payment QR Code.")

upi_id = st.text_input("Enter Your UPI ID")
amount = st.text_input("Enter Amount (optional)")

if st.button("Generate QR Code"):

    if not upi_id.strip():
        st.warning("Please enter your UPI ID.")

    else:
        try:
            result = generate_upi_qr(upi_id, amount)

            st.image(
                result["image"],
                caption="Scan to make payment"
            )

            st.download_button(
                label="Download QR Code",
                data=result["image"],
                file_name="PayQR.png",
                mime="image/png"
            )

            st.success("QR Code Generated Successfully!")

            st.code(result["upi_url"])

        except Exception as e:
            st.error(f"Error: {e}")
