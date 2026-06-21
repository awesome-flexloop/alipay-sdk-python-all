#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TourVoucherInfoQueryopenapiResult(AlipayModel):
    effective_time_end: Optional[str] = None
    effective_time_start: Optional[str] = None
    exp_date: Optional[str] = None
    item_id: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_order_id: Optional[str] = None
    refund_reason: Optional[str] = None
    status: Optional[str] = None
    voucher_id: Optional[str] = None
