'''from pygame import init, mixer, event
init() #inicia o pygame
mixer.music.load('ex021.mp3') #carrega o arquivo
mixer.music.play() #começa a executar
event.wait() #espera a musica terminar antes de finalizar o programa
'''

import playsound
playsound.playsound('ex021.mp3') #mais moderno
