
-- =====================================================
-- PROYECTO OLIST - ANALISIS DE DATOS
-- FASE: VALIDACION Y ANALISIS SQL
-- TABLA: stg_olist_order_payments
-- MOTOR: SQLITE
-- =====================================================


-- =====================================================
-- 1. EXPLORACION DE LA TABLA
-- =====================================================

-- Consultar estructura
PRAGMA table_info(stg_olist_order_payments);

-- Consultar primeros registros
SELECT *
FROM stg_olist_order_payments
LIMIT 10;

-- Cantidad de registros
SELECT COUNT(*) AS total_registros
FROM stg_olist_order_payments;


-- =====================================================
-- 2. CALIDAD DE LOS DATOS
-- =====================================================

-- Identificar valores nulos
SELECT
    COUNT(*) AS total_registros,
    SUM(CASE WHEN order_id IS NULL THEN 1 ELSE 0 END) AS order_id_nulos,
    SUM(CASE WHEN payment_type IS NULL THEN 1 ELSE 0 END) AS payment_type_nulos,
    SUM(CASE WHEN payment_value IS NULL THEN 1 ELSE 0 END) AS payment_value_nulos,
    SUM(CASE WHEN payment_sequential IS NULL THEN 1 ELSE 0 END) AS payment_sequential_nulos,
    SUM(CASE WHEN payment_installments IS NULL THEN 1 ELSE 0 END) AS payment_installments_nulos
FROM stg_olist_order_payments;


-- Identificar filas completamente duplicadas
SELECT
    order_id,
    payment_sequential,
    payment_type,
    payment_installments,
    payment_value,
    COUNT(*) AS cantidad
FROM stg_olist_order_payments
GROUP BY
    order_id,
    payment_sequential,
    payment_type,
    payment_installments,
    payment_value
HAVING COUNT(*) > 1;


-- Cantidad de registros repetidos exactamente
SELECT
    SUM(cantidad - 1) AS registros_duplicados
FROM (
    SELECT COUNT(*) AS cantidad
    FROM stg_olist_order_payments
    GROUP BY
        order_id,
        payment_sequential,
        payment_type,
        payment_installments,
        payment_value
    HAVING COUNT(*) > 1
);


-- =====================================================
-- 3. VALIDACION DE VALORES
-- =====================================================

-- Pagos negativos o iguales a cero
SELECT *
FROM stg_olist_order_payments
WHERE payment_value <= 0;


-- Cuotas iguales a cero o negativas
SELECT *
FROM stg_olist_order_payments
WHERE payment_installments <= 0;


-- Secuencias de pago inválidas
SELECT *
FROM stg_olist_order_payments
WHERE payment_sequential <= 0;


-- Revisar métodos de pago
SELECT DISTINCT payment_type
FROM stg_olist_order_payments;


-- Distribución de métodos de pago
SELECT
    payment_type,
    COUNT(*) AS cantidad
FROM stg_olist_order_payments
GROUP BY payment_type
ORDER BY cantidad DESC;


-- =====================================================
-- 4. ANALISIS GENERAL DE PAGOS
-- =====================================================

SELECT
    COUNT(*) AS total_registros,
    COUNT(DISTINCT order_id) AS pedidos_unicos,
    ROUND(SUM(payment_value), 2) AS total_pagado,
    ROUND(AVG(payment_value), 2) AS promedio_pago,
    ROUND(MIN(payment_value), 2) AS pago_minimo,
    ROUND(MAX(payment_value), 2) AS pago_maximo
FROM stg_olist_order_payments;


-- =====================================================
-- 5. ANALISIS POR METODO DE PAGO
-- =====================================================

SELECT
    payment_type,
    COUNT(*) AS cantidad_pagos,
    COUNT(DISTINCT order_id) AS pedidos_asociados,
    ROUND(SUM(payment_value), 2) AS total_pagado,
    ROUND(AVG(payment_value), 2) AS promedio_pago
FROM stg_olist_order_payments
GROUP BY payment_type
ORDER BY total_pagado DESC;


-- Porcentaje de participación de cada método de pago
SELECT
    payment_type,
    COUNT(*) AS cantidad_pagos,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM stg_olist_order_payments),
        2
    ) AS porcentaje_pagos
FROM stg_olist_order_payments
GROUP BY payment_type
ORDER BY porcentaje_pagos DESC;


-- =====================================================
-- 6. ANALISIS DE CUOTAS
-- =====================================================

SELECT
    payment_installments,
    COUNT(*) AS cantidad_pagos,
    ROUND(SUM(payment_value), 2) AS total_pagado,
    ROUND(AVG(payment_value), 2) AS promedio_pago
FROM stg_olist_order_payments
GROUP BY payment_installments
ORDER BY payment_installments;


-- =====================================================
-- 7. ANALISIS DE SECUENCIA DE PAGOS
-- =====================================================

SELECT
    payment_sequential,
    COUNT(*) AS cantidad_registros,
    COUNT(DISTINCT order_id) AS pedidos_asociados,
    ROUND(AVG(payment_value), 2) AS promedio_pago
FROM stg_olist_order_payments
GROUP BY payment_sequential
ORDER BY payment_sequential;


-- =====================================================
-- 8. PEDIDOS CON VARIOS REGISTROS DE PAGO
-- =====================================================

SELECT
    order_id,
    COUNT(*) AS cantidad_pagos,
    ROUND(SUM(payment_value), 2) AS total_pagado
FROM stg_olist_order_payments
GROUP BY order_id
HAVING COUNT(*) > 1
ORDER BY cantidad_pagos DESC;


-- Cantidad de pedidos con varios registros de pago
SELECT
    COUNT(*) AS pedidos_con_varios_pagos
FROM (
    SELECT order_id
    FROM stg_olist_order_payments
    GROUP BY order_id
    HAVING COUNT(*) > 1
);


-- =====================================================
-- 9. DISTRIBUCION DE VALORES DE PAGO
-- =====================================================

SELECT
    CASE
        WHEN payment_value < 50 THEN 'Menos de 50'
        WHEN payment_value < 100 THEN '50 - 99.99'
        WHEN payment_value < 250 THEN '100 - 249.99'
        WHEN payment_value < 500 THEN '250 - 499.99'
        ELSE '500 o mas'
    END AS rango_pago,

    COUNT(*) AS cantidad_pagos,
    ROUND(SUM(payment_value), 2) AS total_pagado

FROM stg_olist_order_payments
GROUP BY rango_pago
ORDER BY MIN(payment_value);


-- =====================================================
-- 10. RESUMEN FINAL
-- =====================================================

SELECT
    COUNT(*) AS total_registros,
    COUNT(DISTINCT order_id) AS pedidos_unicos,
    COUNT(DISTINCT payment_type) AS metodos_pago,
    ROUND(SUM(payment_value), 2) AS valor_total,
    ROUND(AVG(payment_value), 2) AS promedio_pago,
    SUM(CASE WHEN payment_value <= 0 THEN 1 ELSE 0 END)
        AS pagos_no_positivos
FROM stg_olist_order_payments;
