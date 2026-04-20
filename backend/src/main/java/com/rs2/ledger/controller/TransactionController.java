package com.rs2.ledger.controller;

import com.rs2.ledger.dto.PageResponse;
import com.rs2.ledger.dto.TransactionRequest;
import com.rs2.ledger.dto.TransactionResponse;
import com.rs2.ledger.entity.User;
import com.rs2.ledger.service.TransactionService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.security.SecurityRequirement;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.format.annotation.DateTimeFormat;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.*;

import java.time.Instant;

@RestController
@RequestMapping("/api/transactions")
@RequiredArgsConstructor
@Tag(name = "Transactions", description = "Transaction management endpoints")
@SecurityRequirement(name = "Bearer Authentication")
public class TransactionController {

    private final TransactionService transactionService;

    @PostMapping
    @Operation(summary = "Record a new transaction")
    public ResponseEntity<TransactionResponse> create(
        @Valid @RequestBody TransactionRequest request,
        @AuthenticationPrincipal User currentUser
    ) {
        return ResponseEntity.status(HttpStatus.CREATED)
            .body(transactionService.create(request, currentUser));
    }

    @GetMapping
    @Operation(summary = "List paginated transactions for the authenticated user")
    public ResponseEntity<PageResponse<TransactionResponse>> list(
        @RequestParam(defaultValue = "0")          int page,
        @RequestParam(defaultValue = "10")         int size,
        @RequestParam(defaultValue = "createdAt")  String sortBy,
        @RequestParam(defaultValue = "desc")       String sortDir,
        @RequestParam(required = false)
        @DateTimeFormat(iso = DateTimeFormat.ISO.DATE_TIME) Instant startDate,
        @RequestParam(required = false)
        @DateTimeFormat(iso = DateTimeFormat.ISO.DATE_TIME) Instant endDate,
        @AuthenticationPrincipal User currentUser
    ) {
        return ResponseEntity.ok(
            transactionService.getTransactions(currentUser, page, size, sortBy, sortDir, startDate, endDate)
        );
    }
}
