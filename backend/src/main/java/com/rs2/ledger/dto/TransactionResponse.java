package com.rs2.ledger.dto;

import java.math.BigDecimal;
import java.time.Instant;

public record TransactionResponse(
    Long id,
    BigDecimal amount,
    String currency,
    String description,
    String counterpartyIban,
    Instant createdAt
) {}
