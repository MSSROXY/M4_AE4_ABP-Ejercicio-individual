from tamagotchi import Tamagotchi
from persona import Persona

pet = Tamagotchi("Chimu", "Verde")
roxy = Persona("Roxy", "Solano", pet)

roxy.darle_comida()
roxy.curarlo()
roxy.jugar_con_tamagotchi()

print(pet.salud, pet.felicidad, pet.energia)
