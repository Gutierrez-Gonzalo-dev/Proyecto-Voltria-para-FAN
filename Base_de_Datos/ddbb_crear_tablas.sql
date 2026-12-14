-- ============================================================
-- VOLTRIA MVC - CREACION DE BASE DE DATOS Y ESTRUCTURA
-- Archivo: ddbb_crear_tablas.sql
-- Motor compatible: MariaDB / MySQL (InnoDB, utf8mb4)
--
-- Este script crea la estructura final de voltria_mvc.
-- Consolida la migracion incluida en el SQL original:
--   * carnet_identidad queda asociado a usuario.
--   * inscripcion se relaciona con usuario mediante id_usuario.
--
-- Ejecutar una sola vez sobre una base nueva.
-- Luego ejecutar ddbb_insertar_datos.sql.
-- ============================================================

CREATE DATABASE IF NOT EXISTS `voltria_mvc`
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE `voltria_mvc`;

SET SQL_MODE = "STRICT_TRANS_TABLES,NO_AUTO_VALUE_ON_ZERO";
SET time_zone = "-04:00";
SET NAMES utf8mb4;



-- 1. CREACION DE TABLAS PRINCIPALES

CREATE TABLE `actividad` (
  `id_actividad` int(11) NOT NULL,
  `id_zona` int(11) NOT NULL,
  `id_alerta` int(11) DEFAULT NULL,
  `nombre` varchar(120) NOT NULL,
  `fecha_actividad` datetime NOT NULL,
  `id_sala` int(11) NOT NULL,
  `cupo` int(11) NOT NULL,
  `estado` enum('Próximamente','Inscripciones abiertas','En curso','Finalizada','Cancelada') NOT NULL DEFAULT 'Próximamente',
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `latitud` decimal(10,8) DEFAULT NULL,
  `longitud` decimal(11,8) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `alerta` (
  `id_alerta` int(11) NOT NULL,
  `id_zona` int(11) NOT NULL,
  `fecha_hora` timestamp NOT NULL DEFAULT current_timestamp(),
  `tipo` varchar(30) NOT NULL,
  `fuente` varchar(150) NOT NULL,
  `referencia` varchar(150) NOT NULL,
  `latitud` decimal(10,8) NOT NULL,
  `longitud` decimal(11,8) NOT NULL,
  `estado` enum('Activa','Inactiva','Pendiente','Verificada') NOT NULL DEFAULT 'Pendiente',
  `area_ha` decimal(12,4) DEFAULT NULL,
  `detalles` text DEFAULT NULL,
  `fecha_verificacion` datetime DEFAULT NULL,
  `activo` tinyint(4) NOT NULL DEFAULT 1,
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `bitacora` (
  `id_bitacora` int(11) NOT NULL,
  `id_usuario` int(11) DEFAULT NULL,
  `actor_nombre` varchar(200) DEFAULT NULL,
  `actor_rol` varchar(45) DEFAULT NULL,
  `origen` varchar(32) DEFAULT NULL,
  `tabla_afectada` varchar(45) NOT NULL,
  `id_registro` int(11) DEFAULT NULL,
  `accion` varchar(45) NOT NULL,
  `detalle` text NOT NULL,
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `inscripcion` (
  `id_inscripcion` int(11) NOT NULL,
  `id_actividad` int(11) NOT NULL,
  `id_usuario` int(11) NOT NULL,
  `estado` enum('Confirmada','Cancelada','Pendiente') NOT NULL DEFAULT 'Confirmada',
  `asistencia` enum('Pendiente','Asistió','No asistió','Justificado') NOT NULL DEFAULT 'Pendiente',
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `solicitud` (
  `id_solicitud` int(11) NOT NULL,
  `id_voluntario` int(11) NOT NULL,
  `id_usuario_revisor` int(11) DEFAULT NULL,
  `motivo` varchar(200) NOT NULL,
  `estado` enum('Aprobada','Pendiente','Rechazada') NOT NULL DEFAULT 'Pendiente',
  `fecha_resolucion` datetime DEFAULT NULL,
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `usuario` (
  `id_usuario` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `apellido_paterno` varchar(30) NOT NULL,
  `apellido_materno` varchar(30) DEFAULT NULL,
  `genero` enum('Masculino','Femenino','Otro') NOT NULL,
  `correo` varchar(120) NOT NULL,
  `correo_alterno` varchar(120) DEFAULT NULL,
  `carnet_identidad` varchar(25) DEFAULT NULL,
  `password_hash` varchar(255) NOT NULL,
  `rol` enum('Superadmin','Admin','Voluntario','Usuario','Coordinador') NOT NULL DEFAULT 'Voluntario',
  `activo` tinyint(4) NOT NULL DEFAULT 1,
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `voluntario` (
  `id_voluntario` int(11) NOT NULL,
  `id_usuario` int(11) NOT NULL,
  `fecha_nacimiento` date NOT NULL,
  `disponibilidad` varchar(120) NOT NULL,
  `telefono` varchar(20) NOT NULL,
  `activo` tinyint(4) NOT NULL DEFAULT 1,
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `zona` (
  `id_zona` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `departamento` enum('BN','CB','CH','LP','OR','PD','PT','SC','TJ') NOT NULL DEFAULT 'SC',
  `municipio` varchar(60) NOT NULL DEFAULT 'San Ignacio de Velasco',
  `activo` tinyint(4) NOT NULL DEFAULT 1,
  `fecha_creacion` timestamp NOT NULL DEFAULT current_timestamp(),
  `fecha_actualizacion` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;


-- 2. CLAVES PRIMARIAS, INDICES Y RESTRICCIONES UNIQUE

ALTER TABLE `actividad`
  ADD PRIMARY KEY (`id_actividad`),
  ADD KEY `fk_actividad_zona` (`id_zona`),
  ADD KEY `fk_actividad_alerta` (`id_alerta`);

ALTER TABLE `alerta`
  ADD PRIMARY KEY (`id_alerta`),
  ADD KEY `fk_alerta_zona` (`id_zona`);

ALTER TABLE `bitacora`
  ADD PRIMARY KEY (`id_bitacora`),
  ADD KEY `fk_bitacora_usuario_idx` (`id_usuario`);

ALTER TABLE `inscripcion`
  ADD PRIMARY KEY (`id_inscripcion`),
  ADD UNIQUE KEY `uq_inscripcion_actividad_usuario` (`id_actividad`,`id_usuario`),
  ADD KEY `fk_inscripcion_usuario` (`id_usuario`);

ALTER TABLE `solicitud`
  ADD PRIMARY KEY (`id_solicitud`),
  ADD KEY `fk_solicitud_voluntario` (`id_voluntario`),
  ADD KEY `fk_solicitud_usuario_revisor` (`id_usuario_revisor`);

ALTER TABLE `usuario`
  ADD PRIMARY KEY (`id_usuario`),
  ADD UNIQUE KEY `uq_usuario_correo` (`correo`),
  ADD UNIQUE KEY `uq_usuario_correo_alterno` (`correo_alterno`),
  ADD UNIQUE KEY `uq_usuario_carnet_identidad` (`carnet_identidad`),
  ADD CONSTRAINT `chk_usuario_dominio_rol` CHECK (
    (`rol` = 'Usuario' AND LOWER(`correo`) LIKE '%@gmail.com' AND `correo_alterno` IS NULL)
    OR (`rol` <> 'Usuario' AND LOWER(`correo`) LIKE '%@voltria.eco.bo')
  );

ALTER TABLE `voluntario`
  ADD PRIMARY KEY (`id_voluntario`),
  ADD UNIQUE KEY `uq_voluntario_usuario` (`id_usuario`),
  ADD UNIQUE KEY `uq_voluntario_telefono` (`telefono`);

ALTER TABLE `zona`
  ADD PRIMARY KEY (`id_zona`),
  ADD UNIQUE KEY `uq_zona_nombre` (`municipio`,`nombre`);


-- 3. CAMPOS AUTO_INCREMENT

ALTER TABLE `actividad`
  MODIFY `id_actividad` int(11) NOT NULL AUTO_INCREMENT;

ALTER TABLE `alerta`
  MODIFY `id_alerta` int(11) NOT NULL AUTO_INCREMENT;

ALTER TABLE `bitacora`
  MODIFY `id_bitacora` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=1;

ALTER TABLE `inscripcion`
  MODIFY `id_inscripcion` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=49;

ALTER TABLE `solicitud`
  MODIFY `id_solicitud` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

ALTER TABLE `usuario`
  MODIFY `id_usuario` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=109;

ALTER TABLE `voluntario`
  MODIFY `id_voluntario` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=108;

ALTER TABLE `zona`
  MODIFY `id_zona` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;


-- 4. VISTA DE CONSULTA DE BITACORA

CREATE SQL SECURITY INVOKER VIEW `v_bitacora_lectura` AS
SELECT b.id_bitacora, b.fecha_creacion, b.id_usuario,
 COALESCE(b.actor_nombre, NULLIF(CONCAT_WS(' ',u.nombre,u.apellido_paterno,u.apellido_materno),''), CONCAT('Cuenta histórica #',b.id_usuario),'Sin actor documentado') AS quien,
 COALESCE(b.actor_rol,IF(u.rol IS NULL,NULL,CONCAT(u.rol,' (actual)')),'Sin rol documentado') AS rol,
 COALESCE(b.origen,IF(u.id_usuario IS NULL,'Histórico','Histórico · identidad actual')) AS origen,
 b.tabla_afectada,b.id_registro,b.accion,
 CASE b.accion WHEN 'INSERT' THEN 'Creación' WHEN 'UPDATE' THEN 'Modificación' WHEN 'DELETE' THEN 'Eliminación' WHEN 'INICIO_SESION' THEN 'Inicio de sesión' WHEN 'CIERRE_SESION' THEN 'Cierre de sesión' WHEN 'CONSULTA' THEN 'Consulta' ELSE b.accion END AS operacion,
 b.detalle
FROM bitacora b LEFT JOIN usuario u ON u.id_usuario=b.id_usuario;


-- 5. RELACIONES Y CLAVES FORANEAS DE LAS TABLAS PRINCIPALES

ALTER TABLE `actividad`
  ADD CONSTRAINT `fk_actividad_alerta` FOREIGN KEY (`id_alerta`) REFERENCES `alerta` (`id_alerta`),
  ADD CONSTRAINT `fk_actividad_zona` FOREIGN KEY (`id_zona`) REFERENCES `zona` (`id_zona`);

ALTER TABLE `alerta`
  ADD CONSTRAINT `fk_alerta_zona` FOREIGN KEY (`id_zona`) REFERENCES `zona` (`id_zona`);

ALTER TABLE `bitacora`
  ADD CONSTRAINT `fk_bitacora_usuario` FOREIGN KEY (`id_usuario`) REFERENCES `usuario` (`id_usuario`) ON DELETE SET NULL ON UPDATE CASCADE;

ALTER TABLE `inscripcion`
  ADD CONSTRAINT `fk_inscripcion_actividad` FOREIGN KEY (`id_actividad`) REFERENCES `actividad` (`id_actividad`),
  ADD CONSTRAINT `fk_inscripcion_usuario` FOREIGN KEY (`id_usuario`) REFERENCES `usuario` (`id_usuario`);

ALTER TABLE `solicitud`
  ADD CONSTRAINT `fk_solicitud_usuario_revisor` FOREIGN KEY (`id_usuario_revisor`) REFERENCES `usuario` (`id_usuario`),
  ADD CONSTRAINT `fk_solicitud_voluntario` FOREIGN KEY (`id_voluntario`) REFERENCES `voluntario` (`id_voluntario`);

ALTER TABLE `voluntario`
  ADD CONSTRAINT `fk_voluntario_usuario` FOREIGN KEY (`id_usuario`) REFERENCES `usuario` (`id_usuario`);


-- 6. TABLA DE SALAS Y RELACION COMPUESTA CON ACTIVIDAD

CREATE TABLE `sala` (
 `id_sala` INT NOT NULL AUTO_INCREMENT,
 `id_zona` INT NOT NULL,
 `nombre` VARCHAR(100) NOT NULL,
 `capacidad` INT NOT NULL CHECK (`capacidad` > 0),
 `direccion` VARCHAR(150) DEFAULT NULL,
 `latitud` DECIMAL(10,8) DEFAULT NULL,
 `longitud` DECIMAL(11,8) DEFAULT NULL,
 `activo` TINYINT NOT NULL DEFAULT 1,
 `fecha_creacion` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
 `fecha_actualizacion` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
 PRIMARY KEY (`id_sala`),
 UNIQUE KEY `uq_sala_zona_nombre` (`id_zona`,`nombre`),
 UNIQUE KEY `uq_sala_id_zona` (`id_sala`,`id_zona`),
 CONSTRAINT `fk_sala_zona` FOREIGN KEY (`id_zona`) REFERENCES `zona` (`id_zona`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

ALTER TABLE `actividad` ADD KEY `idx_actividad_sala_fecha` (`id_sala`,`fecha_actividad`),
 ADD CONSTRAINT `fk_actividad_sala_zona` FOREIGN KEY (`id_sala`,`id_zona`) REFERENCES `sala` (`id_sala`,`id_zona`);


-- 7. RESTRICCIONES CHECK ADICIONALES

ALTER TABLE usuario
  ADD CHECK (nombre REGEXP '^[[:alpha:]]+( [[:alpha:]]+)*$'),
  ADD CHECK (apellido_paterno REGEXP '^[[:alpha:]]+( [[:alpha:]]+)*$'),
  ADD CHECK (apellido_materno IS NULL OR apellido_materno REGEXP '^[[:alpha:]]+( [[:alpha:]]+)*$'),
  ADD CHECK (carnet_identidad IS NULL OR carnet_identidad REGEXP '^[0-9]{6,8}$');

ALTER TABLE voluntario ADD CHECK (telefono REGEXP '^([+]591)?[0-9]{8}$');

ALTER TABLE actividad ADD CHECK (cupo > 0);

ALTER TABLE alerta ADD CHECK (area_ha IS NULL OR area_ha >= 0);

ALTER TABLE usuario ADD CHECK (activo IN (0,1));

ALTER TABLE voluntario ADD CHECK (activo IN (0,1));

ALTER TABLE sala ADD CHECK (activo IN (0,1));

ALTER TABLE zona ADD CHECK (activo IN (0,1));

ALTER TABLE alerta ADD CHECK (activo IN (0,1));

ALTER TABLE actividad ADD CHECK ((latitud IS NULL) = (longitud IS NULL)), ADD CHECK (latitud BETWEEN -90 AND 90), ADD CHECK (longitud BETWEEN -180 AND 180);

ALTER TABLE sala ADD CHECK ((latitud IS NULL) = (longitud IS NULL)), ADD CHECK (latitud BETWEEN -90 AND 90), ADD CHECK (longitud BETWEEN -180 AND 180);

ALTER TABLE alerta ADD CHECK ((latitud IS NULL) = (longitud IS NULL)), ADD CHECK (latitud BETWEEN -90 AND 90), ADD CHECK (longitud BETWEEN -180 AND 180);


SET FOREIGN_KEY_CHECKS = 1;
