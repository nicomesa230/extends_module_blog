# extends_module_blog

## Descripción

Este módulo ha sido desarrollado como prueba técnica para Binovo. Su objetivo es **extender el módulo estándar de blogs de Odoo** para permitir la gestión multicompañía de blogs y noticias (posts), cumpliendo los siguientes requisitos:

- Asociar cada blog a una **única compañía**.
- Hacer que las noticias (posts) hereden automáticamente la compañía del blog al que pertenecen.
- Permitir que la compañía se asocie desde la vista formulario del blog.
- Mostrar la compañía en la vista de la noticia, pero sin permitir su modificación (solo lectura, ya que la hereda del blog).
- Los diferentes perfiles de usuario de Odoo solo podrán visualizar y gestionar los blogs y noticias asociadas a su compañía y a las compañías descendientes, respetando la configuración multicompañía de Odoo.

---

## ¿Qué hace el módulo?

- **Asociación de blogs a compañía:**
  - Añade el campo `company_id` en el formulario del blog.
  - El campo es editable solo al crear el blog; después queda de solo lectura.

- **Herencia de compañía en posts:**
  - Los posts heredan automáticamente la compañía del blog padre.
  - El campo `company_id` en el formulario del post es de solo lectura.

- **Seguridad multicompañía:**
  - Se implementan reglas de registro (record rules) para que los usuarios solo vean y gestionen blogs y posts de su compañía o de compañías descendientes.
  - Compatible con los perfiles de usuario estándar de Odoo.

---

## Archivos principales

- `models/blog_blog.py`: Añade y gestiona el campo de compañía en el modelo de blog.
- `models/blog_post.py`: Hace que los posts hereden la compañía del blog y muestra el campo como solo lectura.
- `views/blog_form_view.xml`: Modifica la vista de formulario del blog para incluir el campo de compañía.
- `views/post_form_view.xml`: Modifica la vista de formulario del post para mostrar la compañía como solo lectura.
- `security/ir.model.access.csv` y `security/blog_rules.xml`: Añaden reglas de acceso y record rules para la gestión multicompañía.

---

## Notas técnicas

- El campo `company_id` debe tener el mismo nombre en el modelo y en las vistas para que la herencia y la seguridad funcionen correctamente.
- Las reglas de seguridad aseguran que los usuarios solo puedan ver y gestionar los registros de su compañía o de compañías hijas.
- El campo de compañía en los posts es de solo lectura y se actualiza automáticamente al crear o cambiar el blog asociado.

---

**Autor:**  
Desarrollado por Nico para Binovo  
Año 2025