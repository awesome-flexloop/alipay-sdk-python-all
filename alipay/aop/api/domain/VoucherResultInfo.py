#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherResultInfo(AlipayModel):
    order_id: Optional[str] = None
    order_result: Optional[str] = None
    order_status: Optional[str] = None
    order_time: Optional[str] = None
    voucher_amount: Optional[str] = None
    voucher_id: Optional[str] = None
