import pymupdf

def main():
    pdf = pymupdf.open(r"C:/Users/Mahdi/Downloads/bse TCS.pdf")
    
    splitted_pdf = page_splitter(pdf)
    try:
        toByte = pdf_to_byte(splitted_pdf)
    
        with open ('output.pdf', 'wb') as f:
            f.write(toByte)
    finally:
        pdf.close()
        print("Done")


def pdf_to_byte(pdf): 
    return pdf.tobytes()

def page_splitter(pdf):
    # Creating new pdf and for storing new data
    empty_pdf = pymupdf.open()
    x = 0

    for page in range(len(pdf)):
        width = pdf[page].rect.width
        height = pdf[page].rect.height
        horizontal_midpoint = width / 2
        # print("Width:", width, "\nHeight:", height, "\nMidpoint", horizontal_midpoint)

        if horizontal_midpoint > 306:
            # Creating 2 blank pages
            empty_pdf.new_page(width= horizontal_midpoint, height= height)
            empty_pdf.new_page(width= horizontal_midpoint, height= height)
            page1 = empty_pdf[x]
            x += 1
            page2 = empty_pdf[x]
            x += 1

            # Clipping the page
            clip_left = pymupdf.Rect(0, 0, horizontal_midpoint, height)
            clip_right = pymupdf.Rect(horizontal_midpoint, 0, width, height)

            # Copying left half on page 1
            page1.show_pdf_page(rect= page1.rect, docsrc= pdf, pno= page, clip= clip_left)

            # copying right half on page 2
            page2.show_pdf_page(rect= page2.rect, docsrc= pdf, pno= page, clip= clip_right)
        else:
            empty_pdf.new_page(width= width, height= height)
            pageX = empty_pdf[x]
            x += 1
            pageX.show_pdf_page(rect= pageX.rect, docsrc= pdf, pno= page, clip= None)

    return empty_pdf
        
if __name__ == "__main__":
    main()