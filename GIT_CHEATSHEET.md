# 📋 CHEAT SHEET - Comandos Git Frecuentes

## ⚡ Referencia Rápida

### Ver Estado
```bash
git status                    # Ver cambios actuales
git log --oneline            # Ver historial corto
git log --oneline -5         # Ver últimos 5 commits
git diff                      # Ver cambios específicos
```

### Hacer Cambios
```bash
git add .                     # Preparar todos los cambios
git add archivo.txt           # Preparar un archivo
git commit -m "Descripción"   # Guardar cambios
git commit --amend            # Modificar último commit
```

### Trabajar con Ramas
```bash
git branch                    # Listar ramas locales
git branch -a                 # Listar todas las ramas
git checkout master           # Ir a rama master
git checkout develop          # Ir a rama develop
git checkout -b nueva-rama    # Crear nueva rama
git merge rama-a-fusionar     # Fusionar rama actual
```

### Ver Versiones
```bash
git tag                       # Listar todos los tags
git tag -l -n1               # Listar tags con descripción
git checkout fase1-logrado    # Ir a versión específica
git show fase1-logrado        # Ver detalles del tag
```

### Deshacer Cambios
```bash
git reset HEAD archivo.txt    # Sacar archivo del staging
git checkout -- archivo.txt   # Descartar cambios en archivo
git revert HEAD              # Deshacer último commit
```

## 🔄 Workflow Típico

### Para Fase 2 (Recomendado)
```bash
# 1. Cambiar a rama develop
git checkout develop

# 2. Hacer cambios (editar archivos)
# ...

# 3. Ver cambios
git status
git diff

# 4. Guardar cambios
git add .
git commit -m "feat: Descripción de la feature"

# 5. Cuando esté listo para producción
git checkout master
git merge develop
git tag fase2-logrado -m "Descripción"

# 6. Volver a develop si hay más trabajo
git checkout develop
```

## 📊 Comandos Avanzados

```bash
# Ver historial gráfico
git log --all --oneline --graph --decorate

# Ver quién cambió cada línea
git blame archivo.txt

# Buscar en historial
git log --grep="palabra clave"

# Ver estadísticas
git log --stat
```

## ⚠️ Comandos Peligrosos

```bash
# Cuidado: Estas operaciones son destructivas

# Descartar todos los cambios sin guardar
git reset --hard

# Reescribir historial
git rebase -i HEAD~3

# Eliminar rama
git branch -d rama-a-borrar
```

## 🛠️ Configuración Útil

```bash
# Ver configuración actual
git config --list

# Cambiar nombre de usuario
git config user.name "Nuevo Nombre"

# Cambiar email
git config user.email "nuevo@email.com"
```

---

**Más información:** Ver GIT_CONTROL.md
