# Calculadora CI · Demo de integración continua

[![CI calculadora](https://github.com/elmulix/calc-ci-demo/actions/workflows/ci.yml/badge.svg)](https://github.com/elmulix/calc-ci-demo/actions/workflows/ci.yml)

Repositorio mínimo para la asignatura **Entornos de Integración y Entrega Continua** (Temas 4 y 5).
Una calculadora en Python con pruebas `pytest` y un pipeline de **GitHub Actions** que se ejecuta en cada push y pull request.

## Qué hay dentro

```
calculadora/calc.py          # código de la aplicación
tests/test_calc.py           # pruebas unitarias (pytest)
requirements.txt             # dependencias con versión fija
.github/workflows/ci.yml     # pipeline: lint -> test (+ cobertura)
```

## El pipeline

```mermaid
flowchart LR
  A[push / PR] --> B[lint<br/>flake8]
  B -- ok --> C[test<br/>pytest + cobertura >= 80 %]
  B -- falla --> X[build rojo]
  C -- ok --> V[build verde]
  C -- falla --> X
  C --> R[artefacto: junit.xml + coverage.xml]
```

- **lint**: análisis estático de estilo. Si falla, no se ejecutan las pruebas (feedback rápido).
- **test**: pruebas unitarias; el build falla si una prueba falla o si la cobertura baja del 80 %.
- Los informes JUnit y de cobertura se guardan como artefacto descargable del run.

## Caso guiado (replicable por el alumno)

1. Haz **fork** de este repositorio (botón *Fork*) y clónalo:
   ```bash
   git clone https://github.com/<tu-usuario>/calc-ci-demo.git
   cd calc-ci-demo
   ```
2. Ejecuta en local lo mismo que el pipeline:
   ```bash
   python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   flake8 calculadora tests --max-line-length=100
   pytest -v --cov=calculadora --cov-fail-under=80
   ```
3. En tu fork, abre la pestaña **Actions** y habilita los workflows si GitHub lo pide.
4. **Build rojo**: crea una rama e introduce un error a propósito:
   ```bash
   git switch -c romper-multiplicar
   # en calculadora/calc.py cambia  return a * b  por  return a + b
   git commit -am "Introduce error en multiplicar"
   git push -u origin romper-multiplicar
   ```
   Abre una **pull request** hacia `main`. ¿Qué job falla? ¿Qué prueba y con qué mensaje?
5. **Build verde**: corrige el error, haz commit y push. La PR se actualiza sola y el check pasa a verde.
6. Prueba también a romper el **estilo** (por ejemplo, una línea de más de 100 caracteres) y observa que el job `test` ni siquiera arranca.

> En este repositorio ya existe la rama `demo-build-rojo` con el error de `multiplicar`, para mostrar un run fallido sin preparar nada.

## Preguntas para el debate

- ¿Por qué `lint` va antes que `test`? ¿Qué ganamos al fallar pronto?
- ¿Es buena idea un umbral absoluto de cobertura del 80 % en un proyecto heredado con un 10 %? (ver umbral relativo, Tema 4).
- ¿Cómo protegerías `main` para que no se pueda fusionar una PR en rojo? (*Settings → Branches → Branch protection rules → Require status checks*).

---
Material docente · Maestría en Desarrollo y Operaciones de Software (UNIR). GitHub Actions es una herramienta externa al temario base.
