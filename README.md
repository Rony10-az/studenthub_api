# 🎓 StudentHub API

## 📌 Descripción

StudentHub API es una API REST desarrollada con Django y Django REST Framework que permite gestionar estudiantes y los cursos en los que están inscritos.

El sistema implementa operaciones CRUD completas, relaciones entre entidades y búsqueda de información.

---

## 🛠️ Tecnologías usadas

* Python 3.x
* Django
* Django REST Framework (DRF)
* SQLite
* Postman

---

## ⚙️ Ejecución del proyecto

### 1. Clonar repositorio


git clone <https://github.com/Rony10-az/studenthub_api>
cd studenthub_api


### 2. Crear entorno virtual


python -m venv venv
venv\Scripts\activate


### 3. Instalar dependencias


pip install -r requirements.txt


### 4. Migraciones


python manage.py makemigrations
python manage.py migrate


### 5. Ejecutar servidor


python manage.py runserver


Acceder a:


http://127.0.0.1:8000/



## 📡 Endpoints

### 📚 Courses

| Método | Endpoint           |
| ------ | ------------------ |
| GET    | /api/courses/      |
| POST   | /api/courses/      |
| PUT    | /api/courses/{id}/ |
| DELETE | /api/courses/{id}/ |

---

### 👨‍🎓 Students

| Método    | Endpoint            |
| --------- | ------------------- |
| GET       | /api/students/      |
| POST      | /api/students/      |
| PUT/PATCH | /api/students/{id}/ |
| DELETE    | /api/students/{id}/ |

---

## 🔍 Búsqueda

GET /api/students/?search=juan

## 🔗 Relación entre entidades

Cada estudiante está relacionado con un curso mediante ForeignKey.


# 📸 Evidencias

## 📌 Listado de cursos
![Listado de cursos](docs/GET.png)
![Listado de cursos](docs/GET-FORMAT=JSON.png)

---

## 📌 Creación de curso (POST)
![Creación de curso](docs/POST.png)

---

## 📌 Edición de curso (PUT)
![Edición de curso](docs/PUT-COURSES.png)

---

## 📌 Eliminación de curso (DELETE)
![Eliminación de curso](docs/DELETE-COURSES.png)
![Eliminación de estudiante](docs/DELETE-COMPROBACION%20COURSES.png)

---

## 📌 Listado de estudiantes
![Listado de estudiantes](docs/GET-STUDENTSpng.png)
![Listado de estudiantes](docs/GET-FORMAT=JSON.-STUDENTSpng.png)

---

## 📌 Creación de estudiante (POST)
![Creación de estudiante](docs/POST-STUDENTS.png)

---

## 📌 Edición de estudiante (PUT/PATCH)
![Edición de estudiante](docs/PUT-STUDENTS.png)

---

## 📌 Eliminación de estudiante (DELETE)
![Eliminación de estudiante](docs/DELETE-STUDENTS.png)
![Eliminación de estudiante](docs/DELETE-COMPROBACION%20STUDENTS.png)

---

## 📌 Búsqueda de estudiantes
![Búsqueda de estudiantes](docs/FILTRACIONPORNOMBRE-STUDENTS.png)

---

## 📌 Relación estudiante - curso
![Relación estudiante curso](docs/GET-FORMAT=JSON.-STUDENTSpng.png)
![Relación estudiante curso](docs/GET-STUDENTSpng.png)
## 🧠 Notas técnicas

* CRUD implementado con `ModelViewSet`
* Búsqueda con `SearchFilter`
* Optimización con `select_related`
* Relación con `ForeignKey (CASCADE)`

---

## 👤 Autor

**RONY QUINTANA LLANQUE**
