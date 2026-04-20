package com.rs2.ledger.dto;

import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;

public record RegisterRequest(
    @NotBlank @Size(min = 3, max = 50, message = "Username must be 3-50 characters") String username,
    @NotBlank @Email(message = "Must be a valid email address") String email,
    @NotBlank @Size(min = 8, message = "Password must be at least 8 characters") String password
) {}
