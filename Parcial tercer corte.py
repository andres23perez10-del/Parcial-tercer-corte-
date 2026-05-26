def grupos_mundial():
    equipos = {"Colombia":0 , "Francia":0, "Mexico":0 , "Brasil":0}
    
    print("GRUPOS DEl MUNDIAL")
    print("Escribe 'salir' en el nombre del equipo para ver los resultados finales.\n")

    while True: 
        equipo1 = input("Local: ").strip().title()
        if equipo1.lower() == 'salir': break
        
        equipo2 = input("Visitante: ").strip().title()
        if equipo2.lower() == 'salir': break

        if equipo1 not in equipos or equipo2 not in equipos:
            print("¡Error! Uno de los equipos no pertenece a este grupo. Intenta de nuevo.")
            continue

        try:
            goles1 = int(input(f"Goles de {equipo1}: "))
            goles2 = int(input(f"Goles de {equipo2}: "))
        except ValueError:
            print("Por favor, ingresa números válidos para los goles.")
            continue

        if goles1 > goles2:
            equipos[equipo1] += 3
        elif goles1 < goles2:
            equipos[equipo2] += 3
        else:
            equipos[equipo1] += 1
            equipos[equipo2] += 1
        
        print(f"Resultado registrado: {equipo1} {goles1} - {goles2} {equipo2}\n")
    print("\nTABLA DE POSICIONES")
    tabla_ordenada = sorted(equipos.items(), key=lambda item: item[1], reverse=True)
    
    print(f"{'Puesto':<5} | {'Equipo':<12} | {'Puntos':<6}")
    print("-" * 30)
    for i, (nombre, puntos) in enumerate(tabla_ordenada, 1):
        print(f"{i:<5} | {nombre:<12} | {puntos:<6}")
grupos_mundial()