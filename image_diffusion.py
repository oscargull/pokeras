from diffusers import DiffusionPipeline
import matplotlib.pyplot as plt
import torch

model_id = "lambdalabs/sd-pokemon-diffusers"
pipe = DiffusionPipeline.from_pretrained(model_id)
#pipe = pipe.to("cuda")  # si tienes GPU
pipe.safety_checker = lambda images, **kwargs: (images, [False] * len(images)) # desactivar filtro NSFW. usar a riesgo propio


while True:
    prompt= input("pokemon a generar: ")
    image = pipe(prompt).images[0]

    plt.imshow(image)
    plt.axis('off')  
    plt.show()
