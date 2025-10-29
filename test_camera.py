import time
from picamera2 import Picamera2

print("Iniciando teste da câmera com Picamera2...")

try:
    # 1. Inicializa a câmera
    picam2 = Picamera2()

    # 2. Cria uma configuração de captura
    # (create_still_configuration é para fotos)
    print("Configurando a câmera...")
    config = picam2.create_still_configuration()
    picam2.configure(config)

    # 3. Liga a câmera e espera o foco/exposição
    print("Ligando a câmera...")
    picam2.start()
    time.sleep(2) # Espera 2 segundos

    # 4. Define o nome do arquivo
    image_path = "test_image.jpg"

    # 5. Captura e salva o arquivo
    print(f"Capturando imagem e salvando em {image_path}...")
    picam2.capture_file(image_path)

    # 6. Desliga a câmera
    picam2.stop()
    picam2.close()

    print("\n--- SUCESSO! ---")
    print(f"Imagem salva com sucesso em {image_path}.")

except Exception as e:
    print(f"\n--- FALHA! ---")
    print(f"Ocorreu um erro: {e}")
    # Tenta desligar a câmera se ela foi iniciada
    try:
        picam2.stop()
        picam2.close()
    except:
        pass
