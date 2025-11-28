# M4_AE4_ABP-Ejercicio-individual

# 🐾 Tamagotchi con Programación Orientada a Objetos (OOP)

Este proyecto implementa un pequeño sistema de interacción entre una **Persona** y su **Tamagotchi**, aplicando conceptos fundamentales de **Programación Orientada a Objetos**, como:

- Clases  
- Objetos  
- Métodos  
- Asociación entre clases  
- Encapsulamiento básico  
- (Opcional) Modularización  

---

## 📌 Descripción

El programa define dos clases principales:

### **Clase Tamagotchi**
Representa a una mascota virtual con:
- **Atributos:** nombre, color, salud, felicidad y energía  
- **Métodos:**  
  - `jugar()` → aumenta felicidad y reduce salud  
  - `comer()` → aumenta felicidad y salud  
  - `curar()` → incrementa salud y reduce felicidad  

### **Clase Persona**
Representa a un usuario que puede interactuar con su mascota.  
- **Atributos:** nombre, apellido y un tamagotchi  
- **Métodos:**  
  - `jugar_con_tamagotchi()`  
  - `darle_comida()`  
  - `curarlo()`  

La clase Persona utiliza los métodos del Tamagotchi, demostrando la **asociación entre objetos**.

---