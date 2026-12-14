-- Hotové balíčky slovíčok: ktorá sada patrí balíčku a kto ho má zapnutý.
-- Idempotentná migrácia, dá sa spustiť opakovane (Supabase SQL editor).
--
-- POZOR NA PORADIE: spustiť na produkčnej Supabase DB PRED nasadením kódu.
-- Dnes, Sady aj učenie čítajú user_packs v každom dotaze, bez tabuľky padnú.
-- Opačné poradie je bezpečné: starý kód o tabuľkách nevie.
--
-- Slová sa sem nevkladajú. Sadu balíčka vytvorí server z app/services/packs.py,
-- keď si ho prvý človek zapne.

CREATE TABLE IF NOT EXISTS packs (
    key VARCHAR(60) PRIMARY KEY,
    category_id INTEGER NOT NULL UNIQUE REFERENCES categories(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS user_packs (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    category_id INTEGER NOT NULL REFERENCES categories(id) ON DELETE CASCADE,
    created_at TIMESTAMP DEFAULT (now() AT TIME ZONE 'utc'),
    CONSTRAINT uq_user_packs_user_category UNIQUE (user_id, category_id)
);
CREATE INDEX IF NOT EXISTS ix_user_packs_category_id ON user_packs (category_id);
