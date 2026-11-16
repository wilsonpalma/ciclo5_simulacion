package model;

/**
 * Almacena los resultados de una ejecucion del experimento Monte Carlo.
 */
public class ResultadoExperimento {
    private final int nPuntos;
    private final double piEstimado;
    private final double errorAbsoluto;
    private final double tiempoEjecucion; // en segundos
    private final int puntosDentro;

    public ResultadoExperimento(int nPuntos, double piEstimado, double errorAbsoluto,
                                 double tiempoEjecucion, int puntosDentro) {
        this.nPuntos = nPuntos;
        this.piEstimado = piEstimado;
        this.errorAbsoluto = errorAbsoluto;
        this.tiempoEjecucion = tiempoEjecucion;
        this.puntosDentro = puntosDentro;
    }

    public int getNPuntos() { return nPuntos; }
    public double getPiEstimado() { return piEstimado; }
    public double getErrorAbsoluto() { return errorAbsoluto; }
    public double getTiempoEjecucion() { return tiempoEjecucion; }
    public int getPuntosDentro() { return puntosDentro; }

    @Override
    public String toString() {
        return String.format("ResultadoExperimento[N=%d, pi=%.6f, error=%.6f, tiempo=%.4fs]",
                nPuntos, piEstimado, errorAbsoluto, tiempoEjecucion);
    }
}