import pygame
pygame.init()
pygame.mixer.init()
pygame.mixer.music.load('musica.mpeg')
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)
pygame.quit()
#O código está coreto, mas precisa de uma música para ser reproduzida nos arquivos de python.
#É necessário que o arquivo/música MP3 esteja na pasta dos arquivos python para ser carregada na quarta linha...
#... com o nome que ela foi salva. OU não irá reproduzir.
#Caso o arquivo de áudio esteja em .mpeg você consegue reproduzir desde que ele esteja na mesma pasta dos arquivos python.