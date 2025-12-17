Dentro de la base de datos SQL se necesitará tener inicializado un programa para manejar bases de datos
En mi caso usé XAMPP

Y se usó los siguientes comando para crear la base de datos, tabla y datos

#Base de Datos:
CREATE DATABASE Ejemplo CHARACTER SET utf8mb4;
USE Ejemplo;

#Tabla:
CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(100) NOT NULL

#Datos:
INSERT INTO usuarios (nombre, correo) VALUES
('Paul Sanchez', 'paulelcrack04@gmail.com'),
('Juan Arcos', 'gameplaysextremos@gmail.com');
