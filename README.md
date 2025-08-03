# YouTube Downloader com yt_dlp

Este projeto permite baixar vídeos ou playlists do YouTube com qualidade personalizada, utilizando a biblioteca `yt_dlp`.

## Funcionalidades

- Exibe os formatos disponíveis de vídeo (MP4 sem áudio) e áudio (M4A).
- Permite ao usuário escolher o formato de vídeo manualmente.
- Seleciona automaticamente o melhor áudio M4A (com maior bitrate).
- Faz download e merge do vídeo+áudio em um único arquivo MP4.
- Cria pastas com o nome da playlist e salva os vídeos nela.
- Suporte completo para vídeos individuais e playlists.

## Requisitos

- Python 3.7 ou superior
- Biblioteca `yt-dlp`

## Instalação

1. Clone o repositório ou baixe os arquivos.
2. Instale os requisitos com:

```bash
pip install -r requirements.txt
```

## Uso

### Baixar vídeo individual

```bash
python baixar_video.py
```

Cole a URL do vídeo quando solicitado e escolha a qualidade desejada.

### Baixar playlist

```bash
python baixar_playlist.py
```

Cole a URL da playlist do YouTube. Os vídeos serão baixados automaticamente e salvos na pasta `./videos/Nome da Playlist`.

## Estrutura do Projeto

- `baixar_video.py` — download manual de vídeos com seleção de qualidade.
- `baixar_playlist.py` — download automático da playlist com a melhor qualidade.
- `videos/` — pasta onde os vídeos baixados são armazenados.

## Licença

Este projeto é de uso livre para fins educacionais.
