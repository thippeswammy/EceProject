# EceProject - Computer Vision Projects with Arduino

Small Python computer vision projects that find something in a camera frame (a face, a flame, or a raised finger count) and send a short serial command to an Arduino Uno, which moves servos or switches LEDs.

## Major Components

### 1. [Arduino Uno](./Arduino%20Uno/)
The main folder: the Python vision scripts and the Arduino sketches they talk to.
- **Computer Vision**: Face Tracking, Fire Tracking (HSV and YOLOv8), and finger counting with MediaPipe.
- **Serial Control**: Python sends commands to the Arduino over serial to move servos or switch LEDs.
- **Documentation**: See the detailed [Arduino Uno README](./Arduino%20Uno/README.md).

### 2. [Stereo Camera](./StereoCamera/)
An experiment script adapted from example code, with its input images.

### 3. Prototypes
- **[Test1](./Test1/)** & **[Test3](./Test3/)**: Experimental folders for trying models and script variations.

## Project Structure
Python scripts (vision) and Arduino sketches (C++) are kept side by side in each project folder.
