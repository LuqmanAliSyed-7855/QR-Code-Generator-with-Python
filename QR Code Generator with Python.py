"""Installing the library required to create QR codes. An example of a QR code is generated with certain properties, version, error correction, box size, and border. 
The QR code has the URL data added to it, and an image is created with a black and white design. The picture is then stored in the form of a file, and a success message is shown to affirm the process."""

# Importing the necessary libraries
import qrcode

# Defining a function to generate a QR code
def generate_qr_code(url):
    # Creating a QR code instance with specific settings
    qr = qrcode.QRCode(
        version=1,  
        error_correction=qrcode.constants.ERROR_CORRECT_L, 
        box_size=10, 
        border=4,  
    )

    # Adding URL data to the QR code
    qr.add_data(url)
    qr.make(fit=True)  

    # Creating an image of the QR code with black boxes on a white background
    img = qr.make_image(fill='black', back_color='white')

    # Saving the QR code image as a file
    img.save('qr_code.png')

    # Printing a success message after saving the QR code
    print(f"QR code generated successfully! Saved as 'qr_code.png'.")

# Asking the user to input the URL to generate the QR code
url = input("Enter the URL to generate QR code: ")
generate_qr_code(url)  
