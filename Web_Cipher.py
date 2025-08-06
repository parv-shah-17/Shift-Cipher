import streamlit as st

def encrypt(text, shift):
    encrypted_text = ""
    for char in text:
        encrypted_char = chr((ord(char) + shift) % 0x110000)
        encrypted_text += encrypted_char
    return encrypted_text

def decrypt(text, shift):
    decrypted_text = ""
    for char in text:
        decrypted_char = chr((ord(char) - shift) % 0x110000)
        decrypted_text += decrypted_char
    return decrypted_text

st.title("🔐 Shift Cipher Encryption & Decryption")

operation = st.radio("Choose an operation:", ("Encrypt", "Decrypt"))

message = st.text_area("Enter your message:")
shift = st.number_input("Enter shift value (integer):", step=1, format="%d")

if st.button("Process"):
    if not message:
        st.warning("Please enter a message.")
    else:
        if operation == "Encrypt":
            result = encrypt(message, int(shift))
            st.success("🔒 Encrypted Message:")
        else:
            result = decrypt(message, int(shift))
            st.success("🔓 Decrypted Message:")
        st.code(result, language="text")





##  streamlit run Web_Cipher.py