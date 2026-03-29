from PIL import Image
obr = Image.open("final_pic.png")

def bin_to_sprava(message):
    output = ""
    for i in range(0, len(message), 7):
        temp = message[i:i+7]
        if len(temp) < 7:
            break
        znak = chr(int(temp, 2))
        output += znak
    output = output.split("#")[0]
    return output

def picture_reader(pic):
    pixels = pic.load()
    bm = ""
    for i in range(pic.size[0] * pic.size[1]):
        x = i % pic.size[0]
        y = i // pic.size[0]
        blue_bin = bin(pixels[x,y][2])[2::]
        bm += blue_bin[-1]
    return bm

bin_message = picture_reader(obr)
sprava = bin_to_sprava(bin_message)

print(sprava)