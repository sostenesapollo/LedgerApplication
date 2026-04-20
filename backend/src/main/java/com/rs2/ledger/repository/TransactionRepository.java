package com.rs2.ledger.repository;

import com.rs2.ledger.entity.Transaction;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.time.Instant;

public interface TransactionRepository extends JpaRepository<Transaction, Long> {

    Page<Transaction> findByUserId(Long userId, Pageable pageable);

    @Query("SELECT t FROM Transaction t WHERE t.user.id = :userId AND t.createdAt BETWEEN :start AND :end")
    Page<Transaction> findByUserIdAndDateRange(
        @Param("userId") Long userId,
        @Param("start")  Instant start,
        @Param("end")    Instant end,
        Pageable pageable
    );
}
