import os
import pygame

def main():
    # Pedir la ruta de la carpeta mediante input
    folder_path = input("Introduce la ruta de la carpeta con archivos MP3: ").strip()

    if not os.path.isdir(folder_path):
        print("La ruta especificada no es una carpeta válida.")
        return

    # Escanear los archivos MP3 y guardarlos en una lista
    mp3_files = [f for f in os.listdir(folder_path) if f.lower().endswith('.mp3')]

    if not mp3_files:
        print("No se encontraron archivos MP3 en la carpeta especificada.")
        return

    print("\nArchivos MP3 encontrados:")
    for idx, file in enumerate(mp3_files, 1):
        print(f"{idx}. {file}")

    # Seleccionar archivo para reproducir
    choice = input("\nIntroduce el número del archivo que deseas reproducir: ").strip()
    
    try:
        selected_idx = int(choice) - 1
        if 0 <= selected_idx < len(mp3_files):
            selected_file = mp3_files[selected_idx]
            file_path = os.path.join(folder_path, selected_file)
            pygame.mixer.init()
            current_idx = selected_idx
            while current_idx < len(mp3_files):
                selected_file = mp3_files[current_idx]
                file_path = os.path.join(folder_path, selected_file)
                print(f"Reproduciendo: {selected_file}")
                pygame.mixer.music.load(file_path)
                pygame.mixer.music.play()

                while pygame.mixer.music.get_busy():
                    pygame.time.Clock().tick(10)

                    current_idx +=1
            
        else:
            print("Número de archivo inválido.")
    except ValueError:
        print("Por favor, introduce un número válido.")

if __name__ == "__main__":
    main()