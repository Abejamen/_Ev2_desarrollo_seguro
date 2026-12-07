# Documentación y Trazabilidad del Pipeline CI/CD (Sprint 3)

## 1. Arquitectura del Flujo DevSecOps
Para automatizar la validación de seguridad y el despliegue continuo hacia producción, se implementó un flujo basado en **GitHub Actions** (`.github/workflows/`) integrado con **Jira** mediante Smart Commits y reglas de protección sobre la rama `main`:

1. **Integración Continua y Security Gate (`.github/workflows/dast-security-gate.yml`):**
   * Se dispara automáticamente cada vez que se abre o actualiza un **Pull Request (PR)** dirigido a la rama `main`.
   * Configura el entorno de Python, instala dependencias, ejecuta migraciones y levanta la aplicación Django en modo producción (`DEBUG=False`) en `http://127.0.0.1:8000`.
   * Ejecuta un análisis dinámico de seguridad (**DAST**) utilizando **OWASP ZAP** (`zaproxy/action-baseline`). Si detecta vulnerabilidades críticas o incumplimientos de seguridad, el flujo falla (`fail_action: true`).
   * Exporta el informe de resultados (`report_html.html`) como un artefacto descargable (`owasp-zap-dast-report`).
2. **Bloqueo por Security Gate (Branch Protection Rules):**
   * La rama `main` está protegida en GitHub mediante reglas que exigen que todo cambio pase por un Pull Request y que el check **`OWASP ZAP Baseline Scan`** finalice con éxito antes de habilitar el botón de *Merge*.
3. **Despliegue Continuo (`.github/workflows/cd-deploy.yml`):**
   * Se ejecuta **única y exclusivamente** cuando un Pull Request supera el Security Gate y es fusionado (`push`) en `main`.
   * Despliega automáticamente la nueva versión aprobada hacia el entorno público en la nube.

---

## 2. Guía Paso a Paso del Flujo CI/CD

### Paso 1: Gestión y Planificación en Jira (Sprint 3)
1. En el tablero de **Jira**, dentro del **Sprint 3 - Automatización CI/CD y Despliegue Cloud**, se crea la historia o tarea correspondiente al nuevo avance (ej. `ERP-20: Actualización de interfaz y mejoras en frontend`).
2. Se verifica la vinculación de la integración GitHub–Jira para mantener trazabilidad automática de ramas, commits y Pull Requests.
<img width="1567" height="543" alt="image" src="https://github.com/user-attachments/assets/31776bb2-fef2-4aba-9d34-87acadf799f1" />



---

### Paso 2: Desarrollo en Rama Secundaria y Smart Commit---

Para evitar commits directos sobre `main` y activar el flujo de revisión:
1. Se crea y activa una rama secundaria vinculada al código del ticket de Jira:
   ```bash
   git checkout -b feature/SCRUM-36 Actualización de interfaz y mejoras visuales en frontend
   ```
2. Se realizan las modificaciones en el código fuente (mejoras visuales y estructurales en las plantillas/estáticos del frontend).
3. Se registran los cambios utilizando **Smart Commits** (incluyendo el identificador del ticket en el mensaje) y se suben al repositorio remoto:
   ```bash
   git add .
   git commit -m "SCRUM-36 Actualización de interfaz y mejoras visuales en frontend"
   git push -u origin feature/SCRUM-36 Actualización de interfaz y mejoras visuales en frontend
   ```

---

### Paso 3: Apertura de Pull Request y Validación DAST (Security Gate)
1. En GitHub, se abre un **Pull Request** desde `feature/SCRUM-36 Actualización de interfaz y mejoras visuales en frontend` hacia `main`.
2. De inmediato, GitHub bloquea la fusión (`Merging is blocked`) y lanza el workflow **`DAST Security Gate (OWASP ZAP)`**.
3. El runner de GitHub Actions levanta Django en segundo plano y ejecuta **OWASP ZAP** sobre la aplicación en ejecución, verificando que los cambios en el frontend respeten las cabeceras de seguridad (`Content-Security-Policy`, `X-Frame-Options`, `X-Content-Type-Options`), cookies `HttpOnly` y manejo seguro de errores.
4. Una vez finalizado sin alertas bloqueantes, el check cambia a estado aprobado y se genera el artefacto **`owasp-zap-dast-report`**.
<img width="799" height="366" alt="image" src="https://github.com/user-attachments/assets/55937372-6920-41d3-8777-3d1978c6c09e" />

<img width="1153" height="721" alt="image" src="https://github.com/user-attachments/assets/90b4188e-b286-4ff6-a45d-3cb0051785ca" />


---

### Paso 4: Merge y Despliegue Continuo (CD) en la Nube
1. Con el Security Gate aprobado, se confirma el **Merge** del Pull Request hacia `main`.
2. El evento `push` en `main` dispara automáticamente el workflow **`Despliegue Continuo (CD) a Producción`**.
3. Al finalizar la ejecución en verde, se accede a la URL pública de la aplicación en la nube para comprobar los cambios del frontend reflejados en vivo, y se verifica en Jira el cierre y enlace automático del ticket.

<img width="757" height="469" alt="image" src="https://github.com/user-attachments/assets/20ae4f74-5701-486a-a051-9b67d9e92973" />

ANTES
<img width="830" height="422" alt="image" src="https://github.com/user-attachments/assets/09578a6d-83b2-4be7-b6c5-3bcdd595c17e" />

DESPUES
<img width="1313" height="675" alt="image" src="https://github.com/user-attachments/assets/9df6274f-ae7a-4ef9-bf43-ab9bd1b113a6" />


---

## 3. Tabla de Trazabilidad del Pipeline CI/CD (Sprint 3)

| Ticket Jira (Sprint 3) | Rama y Pull Request | Análisis Automatizado Elegido (SAST o DAST) | Resultado y Evidencia del Security Gate | Mecanismo y Resultado del Despliegue Cloud (CD) |
| :--- | :--- | :--- | :--- | :--- |
| **ERP-20:** Actualización de interfaz y mejoras en frontend | `feature/SCRUM-36 Actualización de interfaz y mejoras visuales en frontend`  `main` (**PR #__**) | **DAST:** OWAS

P ZAP Baseline (`zaproxy/action-baseline@v0.14.0`) ejecutado en GitHub Actions | **Aprobado (`✅`)** tras bloqueo preventivo en rama `main`. Artefacto `owasp-zap-dast-report` generado sin vulnerabilidades bloqueantes. | Despliegue automático mediante GitHub Actions (`cd-deploy.yml`) disparado tras Merge en `main` hacia **Alwaysdata**. Verificado en vivo en: `https://ev4.alwaysdata.net/` |











