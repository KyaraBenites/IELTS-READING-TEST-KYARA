# IELTS V9 — nube GitHub

85 simulacros, 3400 preguntas y traducciones locales de V8 conservadas. Los MP3 se generan en GitHub Actions y se publican en GitHub Pages; no están dentro de este ZIP. Voz sintética británica.

## Instalación desde navegador
1. Extrae el ZIP. Sube todos los archivos visibles de la raíz a main (no el ZIP ni los audios antiguos).
2. En Settings → Pages → Source elige GitHub Actions.
3. Crea un archivo nuevo con nombre `.github/workflows/ielts-cloud.yml` en main. Abre PUBLICAR_EN_GITHUB.yml con Bloc de notas, copia TODO su contenido al archivo nuevo y guarda con Commit changes. Si usaste GitHub Desktop, basta con subir también la carpeta .github incluida.
4. En Actions selecciona Publicar IELTS en la nube → Run workflow si no se inició automáticamente. Comprueba que build y deploy están verdes.
5. Abre tu enlace habitual.

Repositorio público necesario para el alojamiento gratuito estándar. No requiere claves ni cuentas externas. No se usa almacenamiento persistente de artefactos: el sitio publicado contiene los audios y cada nueva compilación los regenera. Los archivos viejos no se copian a la publicación. El progreso permanece local en el navegador.

Las frases no indexadas usan la voz del dispositivo. No se garantiza compatibilidad absoluta del audio.
