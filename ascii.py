import PIL.Image

#resize according to new width
def resize_image(image, new_width=100):
    width,height = image.size
    ratio = height / width 
    new_height = int(new_width * ratio)
    resize_image = image.resize((new_width, new_height))
    return resize_image

#convert each pixel to grayscale
def grayify(image):
    grayscale_image = image.convert("L")
    return grayscale_image


#convert pixels to a string of ascii characters
def pixels_to_ascii(image):
    ASCII = ["@", "#", "$", "%", "?", "*", "+", ";", ":", ",", "."]
    pixels = image.getdata()
    characters = "".join([ASCII[pixel//25] for pixel in pixels])# covert this to a single string with a built in join function
    return characters


def main():
    #attempt to open image from user import
    new_width = 100
    path =input("Enter image path: "  )
    try:
        image = PIL.Image.open(path)
    except :
        print("Unable to find image at specified path.")
        return
         
    #ascii characters used to build the output text

    

    #covert image to ASCII
    new_image_data = pixels_to_ascii(grayify(resize_image(image)))

    #format
    pixel_count = len(new_image_data)
    ascii_image = "\n".join([new_image_data[index:(index+ new_width)] for index in range(0, pixel_count, new_width)])

    #output
    print(ascii_image)

    #save image to ascii_image.txt
    with open("ascii_image.txt", "w") as f:
        f.write(ascii_image)

if __name__ == "__main__":
    main()

