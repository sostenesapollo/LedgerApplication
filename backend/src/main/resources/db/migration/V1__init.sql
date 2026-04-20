CREATE TABLE IF NOT EXISTS users (
    id         BIGSERIAL PRIMARY KEY,
    username   VARCHAR(50)  UNIQUE NOT NULL,
    email      VARCHAR(100) UNIQUE NOT NULL,
    password   VARCHAR(255)        NOT NULL,
    created_at TIMESTAMPTZ         NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS transactions (
    id                BIGSERIAL PRIMARY KEY,
    amount            DECIMAL(19, 4)  NOT NULL,
    currency          VARCHAR(3)      NOT NULL,
    description       VARCHAR(500),
    counterparty_iban VARCHAR(34)     NOT NULL,
    created_at        TIMESTAMPTZ     NOT NULL DEFAULT NOW(),
    user_id           BIGINT          NOT NULL REFERENCES users (id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_transactions_user_id      ON transactions (user_id);
CREATE INDEX IF NOT EXISTS idx_transactions_created_at   ON transactions (created_at);
CREATE INDEX IF NOT EXISTS idx_transactions_user_created ON transactions (user_id, created_at);
