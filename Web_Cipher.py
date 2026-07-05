import streamlit as st

def encrypt(text, shift):
    encrypted_text = ""
    for char in text:
        if char.isupper():
            encrypted_char = chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            encrypted_char = chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            encrypted_char = char
        encrypted_text += encrypted_char
    return encrypted_text

def decrypt(text, shift):
    decrypted_text = ""
    for char in text:
        if char.isupper():
            decrypted_char = chr((ord(char) - 65 - shift) % 26 + 65)
        elif char.islower():
            decrypted_char = chr((ord(char) - 97 - shift) % 26 + 97)
        else:
            decrypted_char = char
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
