package com.rs2.ledger.dto;

public record AuthResponse(
    String token,
    String username,
    String email
) {}
