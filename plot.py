from time import time as unix_now
from pylsl import resolve_stream, StreamInlet, local_clock
import pyqtgraph as pg
from pyqtgraph.Qt import QtCore, QtWidgets
from collections import deque
from datetime import datetime
import csv, os, sys, math

WINDOW_SEC = 10
FS = 130
STREAM_SELECTOR = ('type','ECG')

streams = resolve_stream(*STREAM_SELECTOR)
inlet = StreamInlet(streams[0], max_buflen=FS)

buf_len = WINDOW_SEC * FS
buf = deque(maxlen=buf_len)

save_dir = os.getcwd()
fname = datetime.now().strftime("ecg_%Y%m%d_%H%M%S.csv")
fpath = os.path.join(save_dir, fname)
csv_file = open(fpath, "w", newline="", buffering=1, encoding="utf-8")
writer = csv.writer(csv_file)
writer.writerow(["utc_timestamp","ecg","event"])
flush_buffer = []

app = QtWidgets.QApplication([])
win = pg.plot(title="ECG (LSL)")
curve = win.plot(pen=pg.mkPen(width=1))
win.setLabel('left','ECG'); win.setLabel('bottom','Samples')

def ts_to_int(ts: float):
    return int(math.floor(ts))

def keyPressEvent(evt):
    if evt.key() == QtCore.Qt.Key_M:
        now_lsl  = local_clock()
        now_unix = unix_now()
        offset   = now_unix - now_lsl 

        ts_lsl   = now_lsl + inlet.time_correction()   
        ts_unix  = ts_lsl + offset                     

        flush_buffer.append([ts_unix, '', "MARK"])
        print("<< MARK >>  UTC:", datetime.utcfromtimestamp(ts_unix).isoformat())
win.keyPressEvent = keyPressEvent

def update_plot():
    chunk, stamps = inlet.pull_chunk(timeout=0.0, max_samples=FS//2)
    if stamps:
        now_lsl  = local_clock()
        now_unix = unix_now()
        offset   = now_unix - now_lsl                  

        for (v,), ts_lsl in zip(chunk, stamps):
            ecg_val = float(v)                          
            ts_unix = ts_lsl + offset                  
            buf.append(ecg_val)
            flush_buffer.append([ts_unix, ecg_val, ""])

        curve.setData(list(buf)[-buf_len:])

plot_timer = QtCore.QTimer()
plot_timer.timeout.connect(update_plot)
plot_timer.start(20)

def flush_csv():
    if flush_buffer:
        writer.writerows(flush_buffer)
        flush_buffer.clear()

flush_timer = QtCore.QTimer()
flush_timer.timeout.connect(flush_csv)
flush_timer.start(1000)

def on_close():
    try:
        flush_csv()
    finally:
        csv_file.close()
        print("Saved CSV:", fpath)

app.aboutToQuit.connect(on_close)

if (sys.flags.interactive != 1) or not hasattr(QtCore, 'PYQT_VERSION'):
    QtWidgets.QApplication.instance().exec_()
