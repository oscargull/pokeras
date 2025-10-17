from diffusers import DiffusionPipeline
from PySide6.QtWidgets import *
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt
import sys

app = QApplication(sys.argv)

""" WIDGETS """
# crear ventana
window = QWidget()
window.setWindowTitle("Generador Pokemon")
window.setFixedSize(500, 600)

# layout
main_layout = QVBoxLayout()
main_layout.setAlignment(Qt.AlignCenter)
main_layout.setSpacing(15)
main_layout.setContentsMargins(20, 20, 20, 20)

#titulo
title_label = QLabel("Generador Pokemon")
title_label.setAlignment(Qt.AlignCenter)
title_label.setStyleSheet("font-size: 18px; font-weight: bold; margin-bottom: 10px;")

# prompt
prompt_input = QLineEdit()
prompt_input.setPlaceholderText("Describe tu pokemon...")
prompt_input.setFixedHeight(35)

# boton generar
generate_btn = QPushButton("GENERAR")
generate_btn.setFixedHeight(40)
generate_btn.setStyleSheet("QPushButton { font-weight: bold; }")


# contenedor de imagen
image_label = QLabel()
image_label.setFixedSize(400, 400)
image_label.setStyleSheet("border: 2px solid #ccc; background: #f8f8f8;border-radius: 2px;")
image_label.setAlignment(Qt.AlignCenter)

# imagen por defecto
default_image_path = "./assets/whos_that_pokemon.png"
default_pixmap = QPixmap(default_image_path)
scaled_pixmap = default_pixmap.scaled(400, 400, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
image_label.setPixmap(scaled_pixmap)


# AÑADIR WIDGETS CREADOS
main_layout.addWidget(title_label)
main_layout.addSpacing(10)
main_layout.addWidget(prompt_input)
main_layout.addWidget(generate_btn)
main_layout.addSpacing(10)
main_layout.addWidget(image_label, alignment=Qt.AlignCenter)
main_layout.addSpacing(20) 

window.setLayout(main_layout)

QApplication.processEvents()


""" CARGAR MODELO """
pipe = DiffusionPipeline.from_pretrained("lambdalabs/sd-pokemon-diffusers")
#pipe = pipe.to("cuda")  # si tienes GPU
pipe.safety_checker = lambda images, **kwargs: (images, [False] * len(images)) # quitar filtro NSFW. usar a riesgo propio


""" GENERAR IMAGEN """
def generar_img():
        
    prompt = prompt_input.text().strip()
    if not prompt:
        return
        
    generate_btn.setEnabled(False)

    QApplication.processEvents()
    
    image = pipe(prompt).images[0]

    # guardar imagen
    image.save(f"pokemon_generated_{prompt.replace(' ', '_')}.png")
    
    # mostrar imagen
    qimage = image.toqpixmap()
    scaled = qimage.scaled(380, 380, Qt.KeepAspectRatio, Qt.SmoothTransformation)
    image_label.setPixmap(scaled)
                
    generate_btn.setEnabled(True)

generate_btn.clicked.connect(generar_img) # on click -> funcion de generar 


""" LAUNCH APP """
window.show()
app.exec()
