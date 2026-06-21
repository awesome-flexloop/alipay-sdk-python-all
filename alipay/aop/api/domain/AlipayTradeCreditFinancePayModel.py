#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditFinancePayAccountInfo import CreditFinancePayAccountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeCreditFinancePayModel(AlipayModel):
    amount: Optional[str] = None
    business_type: Optional[str] = None
    currency: Optional[str] = None
    extend_params: Optional[str] = None
    out_request_no: Optional[str] = None
    payee_info: Optional[CreditFinancePayAccountInfo] = None
    payer_info: Optional[CreditFinancePayAccountInfo] = None
    subject: Optional[str] = None
    trade_buyer_id: Optional[str] = None
    trade_no: Optional[str] = None
