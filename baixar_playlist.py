import os
import yt_dlp
from yt_dlp import YoutubeDL


def formatar_tamanho(bytes_val):
    if not bytes_val:
        return "tamanho desconhecido"
    mb = bytes_val / (1024 * 1024)
    return f"{mb:.1f} mb"


def escolher_formatos(info):
    formats = info.get('formats', [])
    titulo = info['title']

    video_only = [
        f for f in formats
        if f.get('acodec') == 'none'
        and f.get('ext') == 'mp4'
        and (f.get('filesize') or f.get('filesize_approx'))
    ]
    video_only.sort(key=lambda f: (f.get('height', 0), f.get('filesize') or f.get('filesize_approx')))

    audio_only = [
        f for f in formats
        if f.get('acodec') != 'none'
        and f.get('vcodec') == 'none'
        and f.get('ext') == 'm4a'
        and (f.get('filesize') or f.get('filesize_approx'))
    ]
    audio_only.sort(key=lambda f: f.get('abr') or 0, reverse=True)

    return video_only, audio_only, titulo


def baixar_com_qualidade(info, video_format_id, audio_format_id, output_path="./videos"):
    titulo = info.get("title", "video")
    safe_title = "".join(c for c in titulo if c.isalnum() or c in " -_").strip()
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'format': f"{video_format_id}+{audio_format_id}",
        'outtmpl': f"{output_path}/{safe_title}.%(ext)s",
        'merge_output_format': 'mp4',
    }

    url = info['webpage_url']
    print(f"\n▶Baixando: {titulo}")
    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
        print("Concluído.")


def processar_playlist(url):
    ydl_opts = {
        'quiet': True,
        'extract_flat': False,  # precisa extrair as informações completas de cada vídeo
    }

    with YoutubeDL(ydl_opts) as ydl:
        playlist_info = ydl.extract_info(url, download=False)

        if 'entries' not in playlist_info:
            print("Nenhuma entrada de playlist encontrada. Verifique a URL.")
            return

        playlist_title = playlist_info.get("title", "playlist")
        output_dir = os.path.join("./videos", "".join(c for c in playlist_title if c.isalnum() or c in " -_").strip())
        os.makedirs(output_dir, exist_ok=True)

        print(f"\n=== Playlist: {playlist_title} ===")
        print(f"Total de vídeos: {len(playlist_info['entries'])}")
        print(f"Salvando em: {output_dir}\n")

        for i, video_info in enumerate(playlist_info['entries'], start=1):
            if not video_info:
                continue
            print(f"\n🔹 [{i}] {video_info.get('title', 'sem título')}")
            video_only, audio_only, titulo = escolher_formatos(video_info)

            if not video_only or not audio_only:
                print("Formatos compatíveis não encontrados. Pulando vídeo.")
                continue


            video_format_id = video_only[-1]['format_id']
            melhor_audio = max(audio_only, key=lambda f: f.get('abr') or 0)
            audio_format_id = melhor_audio['format_id']

            baixar_com_qualidade(video_info, video_format_id, audio_format_id, output_path=output_dir)


if __name__ == "__main__":
    url = input("\nCole a URL da playlist do YouTube: ").strip()
    processar_playlist(url)
