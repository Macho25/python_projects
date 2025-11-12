def intToBin(num):
    bits = [128, 64, 32, 16, 8, 4, 2, 1]
    binary = ""
    for bit in bits:
        if (num - bit) >= 0:
            num -= bit
            binary += "1"
        else:
            binary += "0"
    return binary


ip = input("zadej ip adresu: ").split(".")
bin_ip = ""
for octet in ip:
    bin_ip += intToBin(int(octet))
print(f"V binarce to je {bin_ip}")
