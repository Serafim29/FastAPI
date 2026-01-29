# Teacher Management API

Un API REST pentru gestionarea unei scoli, construit cu **FastAPI** si **SQLite**.

## Caracteristici

- CRUD complet pentru profesori, elevi, note, teme si orar
- Bază de date relationala cu constrangeri de integritate
- Operatii asincrone pentru performanta ridicata
- Validare automata cu Pydantic models
- Documentație automata cu Swagger UI 

## Entitati (Tabele)

|   Entitate    |                Campuri                          |          Relatii        |
|---------------|-------------------------------------------------|-------------------------|
| **Profesori** | `id`, `nume`, `prenume`, `materie`, `email`     |           -             |
|   **Elevi**   | `id`, `nume`, `prenume`, `clasa`, `teacher_id`  | One-to-Many cu Profesori|
|    **Note**   | `id`, `student_id`, `nota`                      |  Many-to-One cu Elevi   |
|    **Teme**   | `id`, `teacher_id`, `descriere`                 | Many-to-One cu Profesori|
|   **Orar**    | `id`, `student_id`, `zi`, `ora`                 | Many-to-One cu Elevi    |

## Tehnologii :

- FastAPI - Framework web modern șs rapid
- SQLite3 - Baza de date usoara si embedded
- Pydantic - Validare și serializare date
- Uvicorn - Server ASGI de mare performanta

