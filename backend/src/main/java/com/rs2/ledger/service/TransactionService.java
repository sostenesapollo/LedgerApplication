package com.rs2.ledger.service;

import com.rs2.ledger.dto.PageResponse;
import com.rs2.ledger.dto.TransactionRequest;
import com.rs2.ledger.dto.TransactionResponse;
import com.rs2.ledger.entity.Transaction;
import com.rs2.ledger.entity.User;
import com.rs2.ledger.repository.TransactionRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Sort;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;
import java.util.Set;

@Service
@RequiredArgsConstructor
public class TransactionService {

    private static final Set<String> SORTABLE_FIELDS = Set.of("createdAt", "amount", "currency");

    private final TransactionRepository transactionRepository;

    @Transactional
    public TransactionResponse create(TransactionRequest request, User currentUser) {
        Transaction tx = Transaction.builder()
            .amount(request.amount())
            .currency(request.currency().toUpperCase())
            .description(request.description())
            .counterpartyIban(request.counterpartyIban().replaceAll("\\s", "").toUpperCase())
            .user(currentUser)
            .build();
        return toResponse(transactionRepository.save(tx));
    }

    @Transactional(readOnly = true)
    public PageResponse<TransactionResponse> getTransactions(
        User currentUser,
        int page, int size,
        String sortBy, String sortDir,
        Instant startDate, Instant endDate
    ) {
        String safeSortBy = SORTABLE_FIELDS.contains(sortBy) ? sortBy : "createdAt";
        Sort sort = sortDir.equalsIgnoreCase("asc")
            ? Sort.by(safeSortBy).ascending()
            : Sort.by(safeSortBy).descending();

        var pageable = PageRequest.of(Math.max(page, 0), Math.min(size, 100), sort);

        Page<Transaction> result = (startDate != null && endDate != null)
            ? transactionRepository.findByUserIdAndDateRange(currentUser.getId(), startDate, endDate, pageable)
            : transactionRepository.findByUserId(currentUser.getId(), pageable);

        return new PageResponse<>(
            result.getContent().stream().map(this::toResponse).toList(),
            result.getNumber(),
            result.getSize(),
            result.getTotalElements(),
            result.getTotalPages(),
            result.isLast()
        );
    }

    private TransactionResponse toResponse(Transaction t) {
        return new TransactionResponse(
            t.getId(), t.getAmount(), t.getCurrency(),
            t.getDescription(), t.getCounterpartyIban(), t.getCreatedAt()
        );
    }
}
