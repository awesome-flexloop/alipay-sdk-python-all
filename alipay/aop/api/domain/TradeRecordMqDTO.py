#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TradeRecordMqDTO(AlipayModel):
    account_no: Optional[str] = None
    account_no_ex: Optional[str] = None
    balance: Optional[str] = None
    biz_name: Optional[str] = None
    biz_ref_no: Optional[str] = None
    biz_summary: Optional[str] = None
    charges_amount: Optional[str] = None
    charges_currency_type: Optional[str] = None
    credit_amount: Optional[str] = None
    currency_type: Optional[str] = None
    debit_amount: Optional[str] = None
    exchange_rate: Optional[str] = None
    other_side_account_name: Optional[str] = None
    other_side_account_no: Optional[str] = None
    other_side_currency_type: Optional[str] = None
    other_summary: Optional[str] = None
    payment_amount: Optional[str] = None
    payment_currency_type: Optional[str] = None
    process_no: Optional[str] = None
    purpose: Optional[str] = None
    summary: Optional[str] = None
    sync_date: Optional[str] = None
    test_mode: Optional[str] = None
    trade_date: Optional[str] = None
    trade_no: Optional[str] = None
    trade_type: Optional[str] = None
    unique_no: Optional[str] = None
