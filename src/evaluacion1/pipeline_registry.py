"""Project pipelines."""
from __future__ import annotations

from kedro.framework.project import find_pipelines
from kedro.pipeline import Pipeline


from evaluacion1.pipelines import limpieza_medicamentos as lm

def register_pipelines() -> dict[str, Pipeline]:
    limpieza_p = lm.create_pipeline()
    return {
        "limpieza": limpieza_p,
        "__default__": limpieza_p
    }
