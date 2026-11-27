# CicloHOJA El Prat

Propuesta ciudadana independiente sobre el ciclo de la hoja y el arbolado en El Prat de Llobregat. No es un documento municipal.

**Autor:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de inteligencia artificial.  
**ORCID:** [0000-0001-8601-1963](https://orcid.org/0000-0001-8601-1963)  
**Licencia:** código bajo MIT (archivo `LICENSE`); la documentación de este repositorio se ofrece bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Contenido

- `inputs.yaml`, `modelo.py`, `test_modelo.py`: modelo financiero y pruebas.
- `gen_schema.py`, `schema.sql`: esquema de seguimiento de lotes.
- `build_docs.py`, `build_plan.py`: generación de `verificacion.md` y `plan_implementacion.md`.
- `arbolado/`: scripts e informe de la estimación de hoja y copa. Los rásteres de caché y la base SQLite se regeneran con los scripts; no se incluyen aquí.

## Qué no se incluye (a propósito)

No se copian al repositorio normas, pliegos ni PDF de terceros (BOE, BOP, AMB, ARC, etc.). Esas fuentes se consultan en sus portales oficiales y se citan en los informes. Tampoco se incluyen volcados de OpenStreetMap que contuvieran correos de terceros.

## Reproducir

```bash
python3 -m pytest -q
python3 modelo.py --json resultados.json
```

Los pasos del arbolado se describen en `arbolado/informe.md`.
