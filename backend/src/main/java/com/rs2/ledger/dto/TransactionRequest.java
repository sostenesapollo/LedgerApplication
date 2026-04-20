package com.rs2.ledger.dto;

import jakarta.validation.constraints.*;

import java.math.BigDecimal;

public record TransactionRequest(

    @NotNull(message = "Amount is required")
    @DecimalMin(value = "0.01", message = "Amount must be greater than zero")
    @Digits(integer = 15, fraction = 4, message = "Amount has too many digits")
    BigDecimal amount,

    @NotBlank(message = "Currency is required")
    @Size(min = 3, max = 3, message = "Currency must be a 3-letter ISO 4217 code")
    @Pattern(regexp = "[A-Z]{3}", message = "Currency must be uppercase letters (e.g. EUR, USD)")
    String currency,

    @Size(max = 500, message = "Description must not exceed 500 characters")
    String description,

    @NotBlank(message = "Counterparty IBAN is required")
    @Pattern(
        regexp = "[A-Z]{2}[0-9]{2}[A-Z0-9]{4,30}",
        message = "Invalid IBAN format (e.g. GB29NWBK60161331926819)"
    )
    String counterpartyIban

) {}
