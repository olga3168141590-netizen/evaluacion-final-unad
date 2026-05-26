# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Estudiante: Olga Yamile Tonguino Portillo
# Programa: Ingeniería de Sistemas
# Problema Seleccionado: Problema 4 - Videoteca Digital
# ==============================================================================

def evaluar_titulos_videoteca(matriz_peliculas, calificacion_minima, ano_limite):
    """
    Recorre la videoteca y cuenta cuántas películas cumplen simultáneamente
    con el umbral de calificación y el año de lanzamiento establecido.
    """
    conteo_coincidencias = 0
    
    for pelicula in matriz_peliculas:
        # Extracción de los datos de la fila según el formato de la matriz
        titulo = pelicula[0]
        ano_lanzamiento = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]
        
        # Validación de la lógica de negocio (Filtro compuesto Y)
        if calificacion >= calificacion_minima and ano_lanzamiento >= ano_limite:
            conteo_coincidencias += 1
            
    return conteo_coincidencias


def ejecutar_sistema():
    # Datos Iniciales: Matriz con 7 títulos (Cumple con el requisito mínimo)
    # Formato: [Título, Año de Lanzamiento, Calificación (1-10), Género]
    videoteca = [
        ["Interstellar", 2014, 9.2, "Ciencia Ficción"],
        ["Inception", 2010, 8.8, "Acción"],
        ["Dune: Part Two", 2024, 9.0, "Ciencia Ficción"],
        ["The Matrix", 1999, 8.7, "Acción"],
        ["Oppenheimer", 2023, 8.9, "Drama"],
        ["Avatar: The Way of Water", 2022, 7.6, "Aventura"],
        ["Blade Runner 2049", 2017, 8.0, "Ciencia Ficción"]
    ]
    
    print("-" * 50)
    print("      SISTEMA DE AUDITORÍA - VIDEOTECA DIGITAL      ")
    print("-" * 50)
    
    # Captura de parámetros por consola (Umbrales dinámicos)
    try:
        umbral_calificacion = float(input("Ingrese la calificación mínima a evaluar (1 - 10): "))
        ano_limite_busqueda = int(input("Ingrese el año límite de lanzamiento (Ej: 2015): "))
        
        # Llamado al módulo de procesamiento
        total_destacados = evaluar_titulos_videoteca(videoteca, umbral_calificacion, ano_limite_busqueda)
        
        # Salida de resultados según el requerimiento de la guía
        print("\n" + "=" * 50)
        print(f" RESULTADO DEL CONTEO:")
        print(f" Cantidad de títulos con calificación >= {umbral_calificacion}")
        print(f" y lanzados a partir del año {ano_limite_busqueda}: {total_destacados}")
        print("=" * 50 + "\n")
        
    except ValueError:
        print("\n[ERROR] Los datos ingresados no son válidos. Intente nuevamente.")

# Línea de ejecución principal
if __name__ == "__main__":
    ejecutar_sistema()