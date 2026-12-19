"""Cari titik potong untuk membuang kata pengisi di awal kalimat (mis. "kira-kira").
python3 find_cut.py audio16k.wav START END KATA_BERIKUT [LO HI]
Memindai dari HI turun ke LO (default START+0.4 .. START+1.2) per 0.05 s, transkrip [t, END] pakai Whisper,
mengambil t terbesar yang transkripnya masih diawali KATA_BERIKUT, lalu mundur 0.06 s. Cetak cut_start."""
import sys, wave, numpy as np, sherpa_onnx
M = "/root/work/sherpa-onnx-whisper-turbo/"
w = wave.open(sys.argv[1]); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
a, b, nxt = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4].lower()
lo = float(sys.argv[5]) if len(sys.argv) > 5 else a + 0.4; hi = float(sys.argv[6]) if len(sys.argv) > 6 else a + 1.2
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M + "turbo-encoder.int8.onnx", decoder=M + "turbo-decoder.int8.onnx",
                                                 tokens=M + "turbo-tokens.txt", language="id", task="transcribe", num_threads=2)
def tr(s, e):
    st = rec.create_stream(); st.accept_waveform(sr, x[int(s * sr):int(e * sr)]); rec.decode_stream(st); return st.result.text.strip().lower()
t = hi
while t >= lo - 1e-6:
    if tr(t, b).startswith(nxt): print(round(t - 0.06, 3)); break
    t -= 0.05
else: print("tidak ketemu; perlebar LO/HI")
