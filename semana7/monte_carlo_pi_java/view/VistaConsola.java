package view;

import model.ResultadoExperimento;
import model.Statistics;
import java.util.List;
import java.util.Map;

/**
 * Vista de consola - Salida por terminal para Java.
 */
public class VistaConsola {
    private final int ancho = 70;

    public void mostrarBienvenida() {
        System.out.println("=".repeat(ancho));
        System.out.println("  SIMULACION MONTE CARLO - ESTIMACION DE pi (JAVA)");
        System.out.println("  Practica 07 - Simulacion (Ciclo 5)");
        System.out.println("=".repeat(ancho));
        System.out.println();
    }

    public void mostrarConfiguracion(List<Integer> tamanos, Long semilla) {
        System.out.println("Configuracion del experimento:");
        StringBuilder sb = new StringBuilder("  Tamanos de muestra: ");
        for (int i = 0; i < tamanos.size(); i++) {
            if (i > 0) sb.append(", ");
            sb.append(Statistics.formatearNumero(tamanos.get(i)));
        }
        System.out.println(sb);
        if (semilla != null) {
            System.out.println("  Semilla: " + semilla + " (resultados reproducibles)");
        } else {
            System.out.println("  Semilla: Aleatoria (resultados diferentes cada ejecucion)");
        }
        System.out.println();
    }

    public void mostrarProgreso(int actual, int total, int nPuntos) {
        System.out.print("  [" + actual + "/" + total + "] Ejecutando con N = " 
                + Statistics.formatearNumero(nPuntos) + "... ");
    }

    public void mostrarResultadoIndividual(ResultadoExperimento resultado) {
        System.out.println("pi ~ " + String.format("%.6f", resultado.getPiEstimado()) + " | "
                + "Error = " + String.format("%.6f", resultado.getErrorAbsoluto()) + " | "
                + "Tiempo = " + Statistics.formatearTiempo(resultado.getTiempoEjecucion()));
    }

    public void mostrarTablaResultados(List<ResultadoExperimento> resultados) {
        System.out.println();
        System.out.println("RESULTADOS FINALES");
        System.out.println("-".repeat(ancho));
        System.out.println(Statistics.imprimirTablaResultados(resultados));
        System.out.println();
    }

    public void mostrarAnalisis(Map<String, Object> analisis) {
        System.out.println("ANALISIS DE CONVERGENCIA");
        System.out.println("-".repeat(ancho));
        ResultadoExperimento mejor = (ResultadoExperimento) analisis.get("mejorAproximacion");
        if (mejor != null) {
            System.out.println("  Mejor aproximacion: N = " + Statistics.formatearNumero(mejor.getNPuntos()));
            System.out.println("  pi ~ " + String.format("%.6f", mejor.getPiEstimado()) 
                    + " (error = " + String.format("%.6f", mejor.getErrorAbsoluto()) + ")");
        }

        Boolean errorDisminuye = (Boolean) analisis.get("errorDisminuyeMonotonamente");
        if (Boolean.TRUE.equals(errorDisminuye)) {
            System.out.println("  El error disminuye monotonamente al aumentar N (ok)");
        } else {
            System.out.println("  El error NO disminuye monotonamente (comportamiento estocastico)");
        }
        System.out.println();
    }

    public void mostrarPreguntasControl() {
        System.out.println("PREGUNTAS DE CONTROL");
        System.out.println("-".repeat(ancho));
        String[] preguntas = {
            "1. Que es Monte Carlo?",
            "2. Por que el error disminuye al aumentar las muestras?",
            "3. Que relacion existe entre precision y costo computacional?",
            "4. Que diferencias se observaron entre Python y Java?",
            "5. En que otros problemas puede utilizarse Monte Carlo?"
        };
        for (String p : preguntas) {
            System.out.println("  " + p);
        }
        System.out.println();
    }

    public void mostrarDespedida() {
        System.out.println("=".repeat(ancho));
        System.out.println("  Simulacion completada.");
        System.out.println("=".repeat(ancho));
    }
}