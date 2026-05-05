import serial

# Establish serial communication
arduino = serial.Serial('COM3', 9600)  # Replace 'COM3' with your port


# Send '0' to Arduino to turn light off
def sendCommend(command):
    if command == 1:
        command = b'1'
    elif command == 2:
        command = b'2'
    elif command == 3:
        command = b'3'
    elif command == 4:
        command = b'4'
    elif command == 5:
        command = b'5'
    else:
        command = b'0'
    arduino.write(command)
