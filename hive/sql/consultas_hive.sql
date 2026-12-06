-- Projeto Integrador V-B - Midias Sociais - Colegio Esperanca
CREATE TABLE IF NOT EXISTS midias_sociais_vb (
palavra_busca STRING,
autor STRING,
nome_autor STRING,
data STRING,
texto STRING,
curtidas INT,
reposts INT,
respostas INT,
link STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
TBLPROPERTIES ("skip.header.line.count"="1");
LOAD DATA INPATH '/projeto_vb/dados/Dados-Bluesky.csv' OVERWRITE INTO TABLE midias_sociais_vb;
SELECT palavra_busca, COUNT(*) AS total_posts FROM midias_sociais_vb GROUP BY palavra_busca ORDER BY total_posts DESC;
SELECT palavra_busca, autor, texto, curtidas, link FROM midias_sociais_vb ORDER BY curtidas DESC LIMIT 10;
SELECT COUNT(*) AS total_geral FROM midias_sociais_vb;
