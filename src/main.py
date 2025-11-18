# main.py
import os
from models.maquina_de_cafe import MaquinaDeCafe

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    machine = MaquinaDeCafe()
    
    while True:
        clear_screen()
        print("--- Máquina de Café TDD ---")
        print(f"Recursos -> Vasos: {machine.cups}, Café: {machine.coffee_oz}oz, Azúcar: {machine.sugar_spoons} cucharadas")
        print("\n1. Seleccionar tamaño de vaso")
        print("2. Añadir azúcar")
        print("3. Dispensar café")
        print("4. Salir")
        
        choice = input("Elige una opción: ")

        if choice == '1':
            size = input("Introduce el tamaño (Pequeño, Mediano, Grande): ")
            try:
                machine.select_cup_size(size)
                print(f"Vaso '{size}' seleccionado.")
            except ValueError as e:
                print(f"Error: {e}")
            input("Presiona Enter para continuar...")

        elif choice == '2':
            spoons = input("¿Cuántas cucharadas de azúcar? ")
            try:
                machine.set_sugar(int(spoons))
                print(f"{spoons} cucharada(s) de azúcar configuradas.")
            except ValueError:
                print("Error: Debes introducir un número válido.")
            input("Presiona Enter para continuar...")

        elif choice == '3':
            result = machine.dispense()
            print(f"\n{result}")
            input("Presiona Enter para continuar...")

        elif choice == '4':
            print("¡Gracias por usar la máquina de café!")
            break
        
        else:
            print("Opción no válida.")
            input("Presiona Enter para continuar...")

if __name__ == '__main__':
    main()