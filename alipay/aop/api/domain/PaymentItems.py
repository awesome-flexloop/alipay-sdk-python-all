#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TuitionMoneyDTO import TuitionMoneyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentItems(AlipayModel):
    allowd_partial_payment: Optional[str] = None
    payment_item_end_time: Optional[str] = None
    payment_item_id: Optional[str] = None
    payment_item_local_name: Optional[str] = None
    payment_item_name: Optional[str] = None
    payment_start_time: Optional[str] = None
    payment_total_amount: Optional[TuitionMoneyDTO] = None
