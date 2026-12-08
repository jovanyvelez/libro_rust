# Comprender la propiedad {#understanding-ownership}

La propiedad (*ownership*) es la característica más distintiva de Rust y tiene
implicaciones profundas para el resto del lenguaje. Permite que Rust ofrezca
garantías de seguridad de memoria sin necesidad de un recolector de basura, así
que es importante entender cómo funciona la propiedad. En este capítulo
hablaremos de la propiedad y de varias características relacionadas: los
préstamos, los *slices* y cómo Rust organiza los datos en memoria.
