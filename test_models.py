import unittest
from app import app, db
from models import Estudiante, Curso, Inscripcion

class TestModelos(unittest.TestCase):

    # 1. Configuración antes de cada prueba
    def setUp(self):
        # Usamos SQLite en memoria para que el test sea rápido y aislado
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        app.config['TESTING'] = True
        self.app_context = app.app_context()
        self.app_context.push()
        db.create_all()

    # 2. Limpieza después de cada prueba
    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    # --- TEST A: Probar que se puede crear un estudiante ---
    def test_crear_estudiante(self):
        # Crear un estudiante ficticio
        nuevo_est = Estudiante(nombre="Carlos Ruiz", email="carlos@ejemplo.com")
        db.session.add(nuevo_est)
        db.session.commit()
        
        # Buscarlo para ver si se guardó
        buscado = Estudiante.query.filter_by(email="carlos@ejemplo.com").first()
        
        # Verificar que existe y los datos son correctos
        self.assertIsNotNone(buscado)
        self.assertEqual(buscado.nombre, "Carlos Ruiz")

    # --- TEST B: Probar la relación Muchos a Muchos (Inscripción) ---
    def test_inscripcion_curso(self):
        # 1. Crear un Estudiante y un Curso
        est = Estudiante(nombre="Ana Gomez", email="ana@ejemplo.com")
        curso = Curso(nombre="Programación 1", codigo="PROG-101")
        db.session.add_all([est, curso])
        db.session.commit()

        # 2. Inscribir al estudiante en el curso (Tabla intermedia)
        inscripcion = Inscripcion(
            fecha_inscripcion="08/01/2026", 
            estudiante_id=est.id, 
            curso_id=curso.id
        )
        db.session.add(inscripcion)
        db.session.commit()

        # 3. Verificar que el estudiante tiene 1 inscripción
        self.assertEqual(len(est.inscripciones), 1)
        # Verificar que esa inscripción corresponde al curso "Programación 1"
        self.assertEqual(est.inscripciones[0].curso.nombre, "Programación 1")

if __name__ == '__main__':
    unittest.main()