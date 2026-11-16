package controller;

import model.MonteCarloPi;
import model.ResultadoExperimento;
import model.Statistics;
import view.VistaConsola;
import java.util.List;
import java.util.Arrays;
import java.util.ArrayList;
import java.util.Map;

/**
 * Controlador principal - Orquesta modelo, vista y flujo del programa (Java).
 */
public class ControladorSimulacion {
    private static final List<Integer> TAMANOS_MUESTRA_POR_DEFECTO = 
            Arrays.asList(1000, 10000, 100000, 1000000);

    private final Long semilla;
    private final List<Integer> tamanosMuesta;
    private MonteCarloPi modelo;
    private final VistaConsola vistaConsola = new VistaConsola();
    private List<ResultadoExperimento> resultados = new ArrayList<>();

    /**
     * Constructor.
     * @param semilla Semilla para reproducibilidad (null = aleatorio)
     * @param tamanosMuesta Lista de tamanos de muestra a probar
     */
    public ControladorSimulacion(Long semilla, List<Integer> tamanosMuesta) {
        this.semilla = semilla;
        this.tamanosMuesta = (tamanosMuesta != null) ? tamanosMuesta : TAMANOS_MUESTRA_POR_DEFECTO;
    }

    public void inicializar() {
        modelo = MonteCarloPi.crearExperimento(semilla);
        vistaConsola.mostrarBienvenida();
        vistaConsola.mostrarConfiguracion(tamanosMuesta, semilla);
    }

    public List<ResultadoExperimento> ejecutar() {
        System.out.println("Iniciando simulaciones...");
        System.out.println();

        int total = tamanosMuesta.size();
        for (int i = 0; i < total; i++) {
            int n = tamanosMuesta.get(i);
            vistaConsola.mostrarProgreso(i + 1, total, n);

            ResultadoExperimento resultado = modelo.ejecutarExperimento(n);
            resultados.add(resultado);

            vistaConsola.mostrarResultadoIndividual(resultado);
        }

        return resultados;
    }

    public void mostrarResultados() {
        vistaConsola.mostrarTablaResultados(resultados);

        Map<String, Object> analisis = Statistics.analizarConvergencia(resultados);
        vistaConsola.mostrarAnalisis(analisis);

        vistaConsola.mostrarPreguntasControl();
    }

    public void finalizar() {
        vistaConsola.mostrarDespedida();
    }

    public List<ResultadoExperimento> ejecutarCompleto() {
        inicializar();
        ejecutar();
        mostrarResultados();
        finalizar();
        return resultados;
    }
}