from app import db

# --- TABLA 1: Estudiantes ---
class Estudiante(db.Model):
    __tablename__ = 'estudiantes'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    
    # Relación para acceder a las inscripciones de este estudiante
    inscripciones = db.relationship('Inscripcion', backref='estudiante', lazy=True)

# --- TABLA 2: Cursos ---
class Curso(db.Model):
    __tablename__ = 'cursos'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    codigo = db.Column(db.String(20), unique=True, nullable=False)

    # Relación para acceder a las inscripciones de este curso
    inscripciones = db.relationship('Inscripcion', backref='curso', lazy=True)

# --- TABLA 3 (INTERMEDIA): Inscripciones ---
class Inscripcion(db.Model):
    __tablename__ = 'inscripciones'
    id = db.Column(db.Integer, primary_key=True)
    fecha_inscripcion = db.Column(db.String(50), nullable=False)
    
    # Llaves foráneas (Conectan Estudiante con Curso)
    estudiante_id = db.Column(db.Integer, db.ForeignKey('estudiantes.id'), nullable=False)
    curso_id = db.Column(db.Integer, db.ForeignKey('cursos.id'), nullable=False)