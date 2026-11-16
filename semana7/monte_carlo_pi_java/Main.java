import controller.ControladorSimulacion;
import java.util.Arrays;
import java.util.List;
import java.util.ArrayList;

/**
 * Punto de entrada principal - Simulacion Monte Carlo para estimar pi (Java).
 * 
 * Uso:
 *   java Main                    # Ejecucion normal con semilla aleatoria
 *   java Main --semilla 42       # Ejecucion reproducible con semilla 42
 *   java Main --tamanos 1000 10000 100000  # Personalizar tamaños
 *   java Main --ayuda            # Mostrar ayuda
 * 
 * Arquitectura: Modelo-Vista-Controlador (MVC)
 * - model/: Logica de simulacion y estadisticas
 * - view/: Interfaz de usuario (consola)
 * - controller/: Orquesta el flujo del programa
 */
public class Main {
    public static void main(String[] args) {
        Long semilla = null;
        List<Integer> tamanos = new ArrayList<>(Arrays.asList(1000, 10000, 100000, 1000000));
        boolean mostrarAyuda = false;

        // Parseo simple de argumentos
        for (int i = 0; i < args.length; i++) {
            switch (args[i]) {
                case "--semilla", "-s" -> {
                    if (i + 1 < args.length) {
                        try {
                            semilla = Long.parseLong(args[++i]);
                        } catch (NumberFormatException e) {
                            System.err.println("Error: Semilla debe ser un numero entero");
                            System.exit(1);
                        }
                    } else {
                        System.err.println("Error: --semilla requiere un valor");
                        System.exit(1);
                    }
                }
                case "--tamanos", "-n" -> {
                    tamanos.clear();
                    while (i + 1 < args.length && !args[i + 1].startsWith("--")) {
                        try {
                            tamanos.add(Integer.parseInt(args[++i]));
                        } catch (NumberFormatException e) {
                            System.err.println("Error: Tamano debe ser un numero entero positivo");
                            System.exit(1);
                        }
                    }
                }
                case "--ayuda", "-h" -> mostrarAyuda = true;
                case "--version", "-v" -> {
                    System.out.println("Monte Carlo Pi Estimator (Java) 1.0");
                    System.exit(0);
                }
                default -> {
                    System.err.println("Argumento desconocido: " + args[i]);
                    System.exit(1);
                }
            }
        }

        if (mostrarAyuda) {
            imprimirAyuda();
            return;
        }

        // Validar tamanos
        for (int n : tamanos) {
            if (n <= 0) {
                System.err.println("Error: Los tamanos de muestra deben ser positivos");
                System.exit(1);
            }
        }

        // Crear y ejecutar controlador
        ControladorSimulacion controlador = new ControladorSimulacion(semilla, tamanos);

        try {
            controlador.ejecutarCompleto();
        } catch (Exception e) {
            System.err.println("\nError inesperado: " + e.getMessage());
            e.printStackTrace();
            System.exit(1);
        }
    }

    private static void imprimirAyuda() {
        System.out.println("Simulacion Monte Carlo para estimar pi (Java)");
        System.out.println();
        System.out.println("Uso:");
        System.out.println("  java Main                    # Ejecucion normal con semilla aleatoria");
        System.out.println("  java Main --semilla 42       # Ejecucion reproducible con semilla 42");
        System.out.println("  java Main --tamanos 1000 10000 100000  # Personalizar tamaños");
        System.out.println("  java Main --ayuda            # Mostrar esta ayuda");
        System.out.println();
        System.out.println("Opciones:");
        System.out.println("  --semilla, -s <valor>    Semilla para reproducibilidad (por defecto: aleatoria)");
        System.out.println("  --tamanos, -n <valores>  Tamanos de muestra a probar (por defecto: 1000 10000 100000 1000000)");
        System.out.println("  --ayuda, -h              Mostrar esta ayuda");
        System.out.println("  --version, -v            Mostrar version");
        System.out.println();
        System.out.println("Ejemplos:");
        System.out.println("  java Main");
        System.out.println("  java Main --semilla 12345");
        System.out.println("  java Main --tamanos 1000 5000 10000 50000 100000");
    }
}