#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceFundTransferDetectModel(AlipayModel):
    monetary_amount: Optional[str] = None
    payment_account: Optional[str] = None
    payment_bank_name: Optional[str] = None
    payment_date: Optional[str] = None
    receipt_account: Optional[str] = None
    receipt_bank_name: Optional[str] = None
    recipient: Optional[str] = None
    recipient_id: Optional[str] = None
    sequence_code: Optional[str] = None
