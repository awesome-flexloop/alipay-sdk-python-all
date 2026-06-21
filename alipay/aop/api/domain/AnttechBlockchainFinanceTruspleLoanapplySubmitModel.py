#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BankAccount import BankAccount
from alipay.aop.api.domain.BeneficialEntity import BeneficialEntity
from alipay.aop.api.domain.FinAttachment import FinAttachment
from alipay.aop.api.domain.TradeInformation import TradeInformation
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceTruspleLoanapplySubmitModel(AlipayModel):
    actual_controllers: Optional[List[BeneficialEntity]] = None
    attachments: Optional[List[FinAttachment]] = None
    beneficiaries: Optional[List[BeneficialEntity]] = None
    borrower_type: Optional[str] = None
    external_credit_grant_id: Optional[str] = None
    external_loan_id: Optional[str] = None
    external_loan_request_id: Optional[str] = None
    external_product_code: Optional[str] = None
    external_user_id: Optional[str] = None
    inst_code: Optional[str] = None
    interest_rate: Optional[str] = None
    loan_amount: Optional[str] = None
    loan_amount_currency: Optional[str] = None
    loan_payment_account_type: Optional[str] = None
    loan_payment_method: Optional[str] = None
    loan_purpose: Optional[str] = None
    loan_quota_type: Optional[str] = None
    loan_term: Optional[str] = None
    loan_term_unit: Optional[str] = None
    penalty_rate: Optional[str] = None
    rate_unit: Optional[str] = None
    receive_account: Optional[BankAccount] = None
    regular_repay_day: Optional[str] = None
    repay_day_type: Optional[str] = None
    repay_mode: Optional[str] = None
    trade_info: Optional[TradeInformation] = None
