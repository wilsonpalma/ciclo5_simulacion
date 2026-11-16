package model;

import java.util.Random;
import java.util.List;
import java.util.ArrayList;

/**
 * Implementa el metodo de Monte Carlo para estimar pi.
 * Genera puntos aleatorios en un cuadrado [-1,1] x [-1,1] y cuenta
 * cuantos caen dentro del circulo unitario inscrito.
 * pi ≈ 4 * (puntos_dentro / total_puntos)
 */
public class MonteCarloPi {
    private final Random generador;
    private static final double PI_REAL = Math.PI;

    /**
     * Constructor con semilla para reproducibilidad.
     * @param semilla Semilla para el generador aleatorio (null = aleatorio)
     */
    public MonteCarloPi(Long semilla) {
        this.generador = (semilla != null) ? new Random(semilla) : new Random();
    }

    /**
     * Genera un punto aleatorio uniforme en el cuadrado [-1, 1] x [-1, 1].
     * @return array double[2] con {x, y}
     */
    public double[] generarPunto() {
        double x = generador.nextDouble() * 2.0 - 1.0; // [-1, 1]
        double y = generador.nextDouble() * 2.0 - 1.0; // [-1, 1]
        return new double[]{x, y};
    }

    /**
     * Verifica si un punto esta dentro del circulo unitario.
     * @param x Coordenada x
     * @param y Coordenada y
     * @return true si x^2 + y^2 <= 1
     */
    public boolean estaDentroCirculo(double x, double y) {
        return (x * x + y * y) <= 1.0;
    }

    /**
     * Ejecuta el experimento Monte Carlo con n puntos.
     * @param nPuntos Numero de puntos a generar
     * @return ResultadoExperimento con los datos de la simulacion
     */
    public ResultadoExperimento ejecutarExperimento(int nPuntos) {
        long inicio = System.nanoTime();
        int puntosDentro = 0;

        for (int i = 0; i < nPuntos; i++) {
            double[] punto = generarPunto();
            if (estaDentroCirculo(punto[0], punto[1])) {
                puntosDentro++;
            }
        }

        long fin = System.nanoTime();
        double tiempoSegundos = (fin - inicio) / 1_000_000_000.0;

        double piEstimado = 4.0 * puntosDentro / nPuntos;
        double errorAbsoluto = Math.abs(piEstimado - PI_REAL);

        return new ResultadoExperimento(nPuntos, piEstimado, errorAbsoluto, tiempoSegundos, puntosDentro);
    }

    /**
     * Ejecuta el experimento para multiples tamanos de muestra.
     * @param tamanosMuesta Lista de tamanos a probar
     * @return Lista de resultados
     */
    public List<ResultadoExperimento> ejecutarMultiple(List<Integer> tamanosMuesta) {
        List<ResultadoExperimento> resultados = new ArrayList<>();
        for (int n : tamanosMuesta) {
            resultados.add(ejecutarExperimento(n));
        }
        return resultados;
    }

    /**
     * Factory para crear instancia con semilla.
     */
    public static MonteCarloPi crearExperimento(Long semilla) {
        return new MonteCarloPi(semilla);
    }
}