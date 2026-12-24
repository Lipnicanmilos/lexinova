-- Ľudský hlas Lexi: koľko znakov sa v mesiaci poslalo do Google Text-to-Speech.
-- Idempotentná migrácia, dá sa spustiť opakovane (Supabase SQL editor).
--
-- Spustiť pred zapnutím LEXI_VOICE v Cloud Rune. Na poradí s nasadením kódu
-- nezáleží: kým je hlas vypnutý, tabuľku nikto nečíta.

CREATE TABLE IF NOT EXISTS voice_usage (
    month VARCHAR(7) PRIMARY KEY,
    characters INTEGER NOT NULL DEFAULT 0
);
