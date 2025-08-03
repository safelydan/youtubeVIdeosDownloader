import yt_dlp
from yt_dlp import YoutubeDL


def formatar_tamanho(bytes_val):
    if not bytes_val:
        return "tamanho desconhecido"
    mb = bytes_val / (1024 * 1024)
    return f"{mb:.1f} mb"


def escolher_formatos(url):
    ydl_opts = {'quiet': True}
    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        formats = info.get('formats', [])
        titulo = info['title']

        print("\nFORMATOS DISPONÍVEIS")
        print(f"Título: {titulo}\n")

        # Vídeo (sem áudio)
        video_only = [
            f for f in formats
            if f.get('acodec') == 'none'
            and f.get('ext') == 'mp4'
            and (f.get('filesize') or f.get('filesize_approx'))
        ]
        video_only.sort(key=lambda f: (f.get('height', 0), f.get('filesize') or f.get('filesize_approx')))

        print("VÍDEO (sem áudio)\n")
        for i, f in enumerate(video_only, start=1):
            resolucao = f"{f.get('height', '?')}p"
            fps = f.get('fps', '?')
            tamanho = formatar_tamanho(f.get('filesize') or f.get('filesize_approx'))
            print(f"{str(i).rjust(2)} - {titulo} - {resolucao.ljust(5)} - {f['ext'].ljust(4)} - {str(fps).rjust(3)}fps - {tamanho.rjust(8)}")

        # Áudio (sem vídeo)
        audio_only = [
            f for f in formats
            if f.get('acodec') != 'none'
            and f.get('vcodec') == 'none'
            and f.get('ext') == 'm4a'
            and (f.get('filesize') or f.get('filesize_approx'))
        ]
        audio_only.sort(key=lambda f: f.get('abr') or 0, reverse=True)

        print("\n=ÁUDIO(m4a)\n")
        for i, f in enumerate(audio_only, start=1):
            abr = f.get('abr', '?')
            ext = f.get('ext', '?')
            tamanho = formatar_tamanho(f.get('filesize') or f.get('filesize_approx'))
            print(f"{str(i).rjust(2)} - {ext.ljust(4)} - {abr}kbps - {tamanho}")

        return video_only, audio_only, titulo


def baixar_com_qualidade(url, video_format_id, audio_format_id, output_path="./videos"):
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'format': f"{video_format_id}+{audio_format_id}",
        'outtmpl': f"{output_path}/%(title)s.%(ext)s",
        'merge_output_format': 'mp4',
    }

    print("\nIniciando download...")
    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
        print("Download concluído.")


if __name__ == "__main__":
    url = input("\nCole a URL do vídeo do YouTube: ")

    video_opts, audio_opts, titulo = escolher_formatos(url)

    # Selecionar vídeo
    v_id_input = input("\nDigite o número do formato de vídeo que deseja baixar: ")

    try:
        v_index = int(v_id_input) - 1
        video_format_id = video_opts[v_index]['format_id']
    except (ValueError, IndexError):
        print("Formato de vídeo inválido selecionado. Saindo.")
        exit(1)

    # Selecionar automaticamente o melhor áudio m4a
    melhores_m4a = [f for f in audio_opts if f.get('ext') == 'm4a']
    if not melhores_m4a:
        print("Nenhum formato de áudio m4a com tamanho conhecido encontrado. Saindo.")
        exit(1)

    melhor_audio = max(melhores_m4a, key=lambda f: f.get('abr') or 0)
    audio_format_id = melhor_audio['format_id']

    print(f"\nÁudio m4a selecionado automaticamente: {melhor_audio['abr']}kbps - ID: {audio_format_id}")

    baixar_com_qualidade(url, video_format_id, audio_format_id, output_path="./videos")
