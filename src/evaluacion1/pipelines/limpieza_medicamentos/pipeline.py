from kedro.pipeline import Pipeline, node, pipeline
from .nodes import limpiar_consultas_node, limpiar_prescripciones_node 

def create_pipeline(**kwargs) -> Pipeline:
    return pipeline([
        # NODO 1: Limpieza de Consultas
        node(
            func=limpiar_consultas_node,
            inputs="consultas_raw",         # El CSV sucio de consultas
            outputs="consultas_limpias",    # El resultado procesado
            name="nodo_limpieza_consultas",
        ),
        
        # NODO 2: Limpieza de Prescripciones
        node(
            func=limpiar_prescripciones_node,
            inputs="medicamentos_raw",    # El CSV sucio de medicinas
            outputs="prescripciones_limpias", # El resultado procesado
            name="nodo_limpieza_prescripciones",
        ),
    ])