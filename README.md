Link to the webe operation: https://drive.google.com/file/d/1_2yiQeGmlpjTlNTfrYIXzNg_RXJncwwc/view?usp=drive_link

About this code repo:

1. Make sure you installed anaconda/miniconda

2. Create the conda environment:
```bash
conda env create -f polar.yaml
conda activate polar
```

3. Connect to the polarH10:
```bash
python Polar2LSL.py
```

4. Create another terminal:
```bash
python plot.py
```

5. A live ECG window will appear. Press M on the window to insert a marker. Close the ECG window to save the CSV file.

