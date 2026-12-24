# Audio Metadata Inspector

Utilitário CLI em Python para inspecionar informações técnicas (duração, bitrate, sample rate e canais) e metadados/tags de arquivos de áudio usando `mutagen`.

## Funcionalidades

- Validação de existência do arquivo e detecção de formatos suportados pelo `mutagen`.
- Exibição de parâmetros técnicos básicos de `audio.info`.
- Listagem de tags/metadados nativos (`easy=False`) ou aviso quando ausentes.
- Suporte a múltiplos arquivos na mesma execução via linha de comando.

## Estrutura do repositório

```text
audio-metadata-inspector/
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
└── audio_metadata.py

```` 
INSTALAÇÃO

python -m venv .venv
# Windows (PowerShell):
.venv\\Scripts\\Activate.ps1
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
_________________________________________________________________________________

COMANDOS A SEREM USADOS 

python audio_metadata.py faixa1.mp3
python audio_metadata.py faixa1.mp3 faixa2.flac faixa3.ogg
_________________________________________________________________________________

No Linux/macOS, também é possível tornar o script executável:

chmod +x audio_metadata.py
./audio_metadata.py faixa1.mp3
___________________________________________________________________________________

Limitações conhecidas
Como usa easy=False, os nomes das tags variam conforme o contêiner/codec (por exemplo, ID3 em MP3, Vorbis Comments em FLAC/OGG).

Alguns formatos sem bitrate exposto em audio.info exibem N/A.
__________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________

Arquivos de mídia locais / testes
*.mp3
*.flac
*.wav
*.ogg
*.m4a



