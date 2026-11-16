package model;

import java.util.List;
import java.util.Map;
import java.util.HashMap;
import java.text.DecimalFormat;

/**
 * Funciones estadisticas y de formateo para el experimento Monte Carlo.
 */
public class Statistics {
    private static final double PI_REAL = Math.PI;
    private static final DecimalFormat DF_NUM = new DecimalFormat("#,###");
    private static final DecimalFormat DF_PI = new DecimalFormat("0.000000");
    private static final DecimalFormat DF_ERROR = new DecimalFormat("0.000000");

    static {
        DF_NUM.setDecimalFormatSymbols(new java.text.DecimalFormatSymbols(java.util.Locale.US));
        DF_PI.setDecimalFormatSymbols(new java.text.DecimalFormatSymbols(java.util.Locale.US));
        DF_ERROR.setDecimalFormatSymbols(new java.text.DecimalFormatSymbols(java.util.Locale.US));
    }

    /**
     * Calcula el error absoluto entre un valor estimado y el real.
     */
    public static double calcularErrorAbsoluto(double valorEstimado, double valorReal) {
        return Math.abs(valorEstimado - valorReal);
    }

    /**
     * Calcula el error absoluto usando pi como valor real por defecto.
     */
    public static double calcularErrorAbsoluto(double valorEstimado) {
        return calcularErrorAbsoluto(valorEstimado, PI_REAL);
    }

    /**
     * Calcula el error relativo porcentual.
     */
    public static double calcularErrorRelativo(double valorEstimado, double valorReal) {
        if (valorReal == 0) return Double.POSITIVE_INFINITY;
        return Math.abs(valorEstimado - valorReal) / Math.abs(valorReal) * 100.0;
    }

    /**
     * Formatea un tiempo en segundos a representacion legible.
     */
    public static String formatearTiempo(double segundos) {
        if (segundos < 0.001) {
            return String.format("%.2f µs", segundos * 1_000_000);
        } else if (segundos < 1) {
            return String.format("%.2f ms", segundos * 1000);
        } else if (segundos < 60) {
            return String.format("%.4f s", segundos);
        } else {
            return String.format("%.2f min", segundos / 60);
        }
    }

    /**
     * Formatea un numero entero con separadores de miles (usando punto).
     */
    public static String formatearNumero(int numero) {
        return DF_NUM.format(numero).replace(",", ".");
    }

    /**
     * Analiza la convergencia de los resultados.
     */
    public static Map<String, Object> analizarConvergencia(List<ResultadoExperimento> resultados) {
        Map<String, Object> analisis = new HashMap<>();
        if (resultados.isEmpty()) return analisis;

        double[] errores = new double[resultados.size()];
        int[] tamanos = new int[resultados.size()];

        for (int i = 0; i < resultados.size(); i++) {
            errores[i] = resultados.get(i).getErrorAbsoluto();
            tamanos[i] = resultados.get(i).getNPuntos();
        }

        // Verificar si el error disminuye monótonamente
        boolean errorDisminuye = true;
        for (int i = 0; i < errores.length - 1; i++) {
            if (errores[i] < errores[i + 1]) {
                errorDisminuye = false;
                break;
            }
        }

        // Mejor aproximación (menor error)
        int mejorIdx = 0;
        double minError = errores[0];
        for (int i = 1; i < errores.length; i++) {
            if (errores[i] < minError) {
                minError = errores[i];
                mejorIdx = i;
            }
        }
        ResultadoExperimento mejor = resultados.get(mejorIdx);

        analisis.put("errorDisminuyeMonotonamente", errorDisminuye);
        analisis.put("mejorAproximacion", mejor);
        analisis.put("errores", errores);
        analisis.put("tamanos", tamanos);

        return analisis;
    }

    /**
     * Genera una tabla formateada con los resultados (formato markdown).
     */
    public static String imprimirTablaResultados(List<ResultadoExperimento> resultados) {
        StringBuilder sb = new StringBuilder();
        sb.append("| N (puntos) | pi estimado | Error absoluto | Tiempo Java |\n");
        sb.append("|------------|------------|----------------|-------------|\n");

        for (ResultadoExperimento r : resultados) {
            String nStr = formatearNumero(r.getNPuntos());
            String piStr = DF_PI.format(r.getPiEstimado());
            String errorStr = DF_ERROR.format(r.getErrorAbsoluto());
            String tiempoStr = formatearTiempo(r.getTiempoEjecucion());
            sb.append(String.format("| %s | %s | %s | %s |\n", nStr, piStr, errorStr, tiempoStr));
        }

        return sb.toString();
    }
}