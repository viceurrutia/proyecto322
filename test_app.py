import unittest
import os

class TestAppBasico(unittest.TestCase):
    def test_archivo_existe(self):
        self.assertTrue(os.path.exists("app.py"))

    def test_ruta_hello_definida(self):
        with open("app.py", "r", encoding="utf-8") as f:
            contenido = f.read()
        self.assertIn("@app.route('/hello')", contenido)

if __name__ == "__main__":
    unittest.main()