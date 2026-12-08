import streamlit as st
import pymupdf
import sys
import os

# Getting project root directory
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Adding project root to python path
sys.path.append(ROOT_DIR)

from main import page_splitter, pdf_to_byte

def main():
    st.title("Pdf page splitter")
    # New uploader key 
    if "uploader_key" not in st.session_state:
        st.session_state.uploader_key = 0

    # New session state
    if "uploaded_pdf" not in st.session_state:
        st.session_state.uploaded_pdf = None

    file = st.file_uploader("Choose a file", 
                            type = ['pdf'], 
                            accept_multiple_files= False,
                            key= f"pdf_{st.session_state.uploader_key}")

    if st.button("Process PDF"):
        if file is None:
            st.warning("Upload a document")
        else: 
            try:
            # Attempting to read pdf
                with st.spinner("Uploading.. Please wait"):
                # Step 1: Read uploaded PDF
                    pdf_reader = pymupdf.open(
                    stream = file.getvalue(),
                    filetype= 'pdf'
                )
                    try:
                        # Step 2: Check encryption
                        if pdf_reader.is_encrypted:
                            st.error("This PDF is password-protected")
                        else:
                            # Step 3: Split PDF pages
                            splitted_pages = page_splitter(pdf_reader)

                            try:
                                # Step 4: Convert processed PDF to bytes
                                pdf_bytes = pdf_to_byte(splitted_pages)
                                st.success("File uploaded successfully")
                                st.write(f"File name {file.name}")
                                st.write(f"File type {file.type}")
                                st.write(f"File size {file.size / (1024 * 1024):.2f}mbs")
                            finally:
                                splitted_pages.close()

                        # New session state
                    finally:
                        pdf_reader.close()

                st.session_state.uploaded_pdf = pdf_bytes
                st.download_button(
                label= "Download Pdf",
                data= st.session_state.uploaded_pdf,
                file_name= f"{file.name}_splitted.pdf",
                mime= "application/pdf"
                )
            except Exception as e:
                st.error(f"Error processing pdf: {e}")
    if st.button("Reset"):
        st.session_state.uploader_key += 1
        st.session_state.uploaded_pdf = None
        st.rerun()


    # with open(f"{uploaded_file.name}", 'rb') as file:


if __name__ == "__main__":
    main()