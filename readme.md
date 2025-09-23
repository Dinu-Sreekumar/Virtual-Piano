# Virtual Piano

Ever wanted to play music just by waving your hands? This project turns that idea into reality! Using your webcam, it tracks your hand movements and lets you play a virtual piano that appears right on your screen. It's all powered by a bit of Python, OpenCV for the camera magic, and Google's MediaPipe for understanding where your hands are.



---

## What You'll Need

Before we get started, let's make sure you have everything you need:

* **Python 3.10** (or a newer, compatible version).
* A working **webcam**.
* A folder named **`sounds`** in the same directory as the project. Make sure it's filled with the note audio files (C.wav, D.wav, etc.).

---
## Screenshots

# Screenshot of the code

![Project Screenshot 1](./Screenshot/piano_code1.png)
![Project Screenshot 1](./Screenshot/piano_code2.png)
![Project Screenshot 1](./Screenshot/piano_code3.png)

## Let's Get It Running

Ready to play? Just follow these two main steps to get everything set up.

### 1. Setting Up Your Workspace

First, we'll create a dedicated space for this project's tools. This is called a virtual environment, and it helps keep all the necessary Python packages bundled together without messing with other projects you might have. The project's `.gitignore` file is set up to ignore these local environment folders, which is why you need to create your own.

1.  **Create and Activate the Environment**

    Open your terminal or command prompt right here in the project's main folder and type this in to create the environment:
    ```sh
    python -m venv venv
    ```
    Next, you'll need to activate it:
    * **On Windows**: `venv\Scripts\activate`
    * **On macOS/Linux**: `source venv/bin/activate`

2.  **Install the Dependencies**

    Now that your environment is active, let's install everything this project needs to run. It's just one simple command:
    ```sh
    pip install -r requirements.txt
    ```

### 2. Launching the Piano

With all the tools installed, you're ready for the fun part!

* **On Windows:**
    The easiest way is to just double-click the `Run.bat` file.

* **On macOS / Linux (or from the terminal):**
    Make sure your virtual environment is still active and run the script with this command:
    ```sh
    python virtual_piano.py
    ```

A window should pop up showing the piano and your webcam video. To close the program, just click on that window and press the 'q' key. Enjoy!