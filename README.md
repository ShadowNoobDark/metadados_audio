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