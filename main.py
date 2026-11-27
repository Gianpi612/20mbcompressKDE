import os
import subprocess
import sys

def calcola_bitrate_video(percorso_video):
    ffprobe_output = subprocess.run(
    [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        percorso_video
    ],
    capture_output=True,
    text=True
    )
    # per trovare il bitrate video a cui puntare 
    # target_size * 8 / durata_video - bitrate audio
    bit_per_byte = 8
    conversione_kbps = 1000
    target_size = 18 
    bitrate_audio = 128
    durata_video = float(ffprobe_output.stdout)
    bitrate_video = target_size * bit_per_byte * conversione_kbps / durata_video - bitrate_audio
    return bitrate_video

def comprimi(percorso_video):
    nome_file = os.path.basename(percorso_video)
    nome_file_compresso = "GCompressed_" + nome_file
    bitrate_video = calcola_bitrate_video(percorso_video)

    comando_ffmpeg = [
        "ffmpeg",
        "-y",
        "-i", percorso_video,
        "-c:v", "libx264",
        "-b:v", f"{bitrate_video:.0f}k",
        "-c:a", "aac",
        "-b:a", "128k",
        nome_file_compresso
    ]

    risultato_ffmpeg = subprocess.run(comando_ffmpeg)
    return risultato_ffmpeg


def manda_notifica(testo_notifica:str, titolo_notifica: str):
    subprocess.run(
    [
        "notify-send",
        f"{titolo_notifica}",
        f"{testo_notifica}",
        "-a",
        "GCompress"
    ]
    )

input_utente = sys.argv[1]

# todo aggiungere più controlli
if os.path.isfile(input_utente):
    print("esiste")
    manda_notifica("Inizio della compressione in corso...","Inizio compressione")
    risultato_ffmpeg = comprimi(input_utente)
    
    if risultato_ffmpeg.returncode == 0:
        print("OK")
        manda_notifica("La compressione è stata completata con successo", f"Compressione completata")
    else:
        manda_notifica("Si è verificato un errore", "ERRORE")