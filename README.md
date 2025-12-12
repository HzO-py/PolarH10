## Reference: https://github.com/markspan/PolarBand2lsl

## Usage 

1. Make sure you installed anaconda or miniconda.

2. Create the conda environment:
```bash
conda env create -f polar.yaml
conda activate polar
```

If failed, please install the necessary packages one by one....

3. Manually connect to the Polar device by PC's bluetooth (double check and disconnect to the mobile before)

4. Run it to get the MAC address
```bash
python Polar_MAC.py
```

Replace the MAC **ADDRESS** in the main function of Polar2LSL.py

5. Connect to the polarH10, run:
```bash
python Polar2LSL.py
```

until it shows like
```bash
---------Device connected--------------
Model Number: H10
Manufacturer Name: Polar Electro Oy
Battery Level: 100%
Collecting GATT data...
Writing GATT data...
Collecting ECG data...
Running: Press a key to quit
```

Keep this terminal to send the continuous ECG.

6. Create another terminal and run:
```bash
python plot.py
```

A live ECG window will appear to receive data from the previous terminal. Wait for around 20 secs until it plots the ECG waveform.

7. Close the ECG window directly to save the CSV file. You can see the saved path.

8. (Option) You can choose to press M on the window to insert a time marker at any time. You can find your "MARK"s in it, and please remember to delete these "MARK"s lines for analysis.

