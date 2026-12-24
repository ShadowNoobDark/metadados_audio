#!/usr/bin/env python3
import sys
import os
from mutagen import File

def print_metadados(caminho):
    if not os.path.isfile(caminho):
        print(f"[ERRO] Arquivo não encontrado: {caminho}")
        return

    audio = File(caminho, easy=False)

    if audio is None:
        print("[ERRO] Formato de áudio não suportado")
        return

    print("\n==============================")
    print(f"Arquivo: {os.path.basename(caminho)}")
    print(f"Formato: {type(audio).__name__}")

    if audio.info:
        print("\n--- Informações Técnicas ---")
        print(f"Duração: {int(audio.info.length)} segundos")
        print(f"Bitrate: {getattr(audio.info, 'bitrate', 'N/A')} bps")
        print(f"Sample Rate: {getattr(audio.info, 'sample_rate', 'N/A')} Hz")
        print(f"Canais: {getattr(audio.info, 'channels', 'N/A')}")

    if audio.tags:
        print("\n--- Metadados (Tags) ---")
        for tag, valor in audio.tags.items():
            print(f"{tag}: {valor}")
    else:
        print("\n[INFO] Nenhuma tag encontrada")

    print("==============================\n")


def main():
    if len(sys.argv) < 2:
        print("Uso:")
        print("  python audio_metadata.py arquivo.mp3")
        sys.exit(1)

    for arquivo in sys.argv[1:]:
        print_metadados(arquivo)


if __name__ == "__main__":
    main()
