#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DepositBackInfo(AlipayModel):
    bank_ack_time: Optional[str] = None
    dback_amount: Optional[str] = None
    dback_status: Optional[str] = None
    est_bank_receipt_time: Optional[str] = None
    has_deposit_back: Optional[str] = None
