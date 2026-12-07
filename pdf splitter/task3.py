import pymupdf

pdf = pymupdf.open(r"C:\Users\Mahdi\Downloads\bse TCS.pdf")

# Getting the page
page = pdf[2]
print(page.rect)

# Calculating dimensions
width = page.rect.width
height = page.rect.height
horizontal_midpoint = page.rect.width / 2
print("Width:", width, "\nHeight:", height, "\nMidpoint:", horizontal_midpoint)

# output
# New empty pdf
empty_pdf = pymupdf.open()
# Adding 2 blank pages
# Creating pages with dimensions
empty_pdf.new_page(width= horizontal_midpoint, height = height)
empty_pdf.new_page(width= horizontal_midpoint, height = height)

page1 = empty_pdf[0]
page2 = empty_pdf[1]

# Defining clipping region
left_clip = pymupdf.Rect(0, 
                         0, 
                         horizontal_midpoint, 
                         height)

right_clip = pymupdf.Rect(horizontal_midpoint,
                          0,
                          width,
                          height)
# Copy left half
page1.show_pdf_page(
    rect=page1.rect,
    docsrc=pdf,
    pno=2,
    clip=left_clip
)

page2.show_pdf_page(
    rect= page2.rect,
    docsrc= pdf,
    pno= 2,
    clip= right_clip
)

# Save output
empty_pdf.save("output.pdf")
print("Completed")
# 1. Create an empty PDF document.
# 2. Add two blank pages, each having half the original width and the original height.
# 3. Copy the left region onto the first page.
# 4. Copy the right region onto the second page.
# 5. Save the output PDF and visually verify it.