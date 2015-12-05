#! /usr/bin/python

# generate a pdf from the project documentation.
# cat is used to combine each md file together.
# Pandoc is used to render the markdown into a pdf.
# LibreOffice converts the parts list into a pdf.
# pdftk merges the two pdfs.

# NOTE: On Mac OS X if Libreoffice is running it may fail to convert the parts
# list to pdf, causing PDFTK to fail. To work around this issues make sure
# libreoffice isn't running.

import sys
import os

# set platform
if sys.platform == 'darwin' and os.name == 'posix':
    mode = 'mac'
else:
    mode = 'linux'

newpage = (r'"\\\newpage"')  # The Pandoc code for adding a page separator

# cat md files
print("catting files")
# Create a temp title page so the Pandoc "/newpage" control code can be added
os.system("cp ./TitlePage ./TitlePageTemp.md; echo {} >> ./TitlePageTemp.md".format(newpage))
os.system('echo "\n" >> ./TitlePageTemp.md')
os.system("cat ./TitlePageTemp.md ./Electronics.md ./Frame.md ./Thrust.md ./Research.md > ./temp.md")

# convert result to pdf
print("running pandoc")
os.system("pandoc -V geometry:margin=.5in -V fontsize=12pt -V mainfont='Arial' temp.md --latex-engine=xelatex -o TechnicalReportTemp.pdf")

# get parts_list from github
print("Downloading Parts List ")
os.system("wget https://github.com/Kristian-Charboneau/KARR/raw/master/Documentation/parts_list.ods")
# convert partslist to pdf
print("Running libreoffice")
if mode == 'mac':
    os.system("/Applications/LibreOffice.app/Contents/MacOS/soffice --headless --convert-to pdf ./parts_list.ods")
else: # assume system is linux and has libreoffice installed
    os.system("libreoffice --headless --convert-to pdf ./parts_list.ods")

# Merge main pdf and partslist pdf
print("running pdftk")
os.system("pdftk ./TechnicalReportTemp.pdf ./parts_list.pdf cat output TechnicalReport.pdf")

# cleanup by removing temporary files
print("cleaning up")
os.system("rm ./temp.md ./TechnicalReportTemp.pdf ./TitlePageTemp.md ./parts_list.ods ./parts_list.pdf")
