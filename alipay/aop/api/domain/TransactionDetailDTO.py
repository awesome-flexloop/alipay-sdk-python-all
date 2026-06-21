#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TransactionAmountModifierDTO import TransactionAmountModifierDTO
from alipay.aop.api.domain.TransactionAuthenticationDetailDTO import TransactionAuthenticationDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransactionDetailDTO(AlipayModel):
    amount: Optional[str] = None
    amount_modifiers: Optional[List[TransactionAmountModifierDTO]] = None
    authentication_details: Optional[TransactionAuthenticationDetailDTO] = None
    barcode_identifier: Optional[str] = None
    currency_code: Optional[str] = None
    dpan_identifier: Optional[str] = None
    identifier: Optional[str] = None
    merchant_name: Optional[str] = None
    nominal_amount: Optional[str] = None
    primary_funding_source_description: Optional[str] = None
    raw_merchant_name: Optional[str] = None
    transaction_date: Optional[str] = None
    transaction_identifier: Optional[str] = None
    transaction_status: Optional[str] = None
    transaction_type: Optional[str] = None
