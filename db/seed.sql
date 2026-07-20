CREATE TABLE IF NOT EXISTS tb_usuarios (
    ID_Usuario      INTEGER     PRIMARY KEY     AUTOINCREMENT,
    Nm_Usuario      TEXT        UNIQUE          NOT NULL,
    Ds_Email        TEXT        UNIQUE          NOT NULL,
    Hs_Senha        TEXT                        NOT NULL,
    Dt_CriadoEm     TIMESTAMP   DEFAULT         CURRENT_TIMESTAMP  
);

INSERT OR IGNORE INTO tb_usuarios (Nm_Usuario, Ds_Email, Hs_Senha) VALUES
    ('teste', 'teste@teste.com', 'scrypt:32768:8:1$Ah8YKrfarVI4NrKh$d4d8ead3c1e9aa90394a298b754450fe611584457b3d156834b214c7da87079e47dd80ede29ce92c21be0adf4eddca506d1d839292d103c664432affe23a10ea');