#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HelloBikeVoucherInfo(AlipayModel):
    prize_id: Optional[str] = None
    total_amount: Optional[str] = None
    valid_time: Optional[str] = None
    voucher_desc: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_status: Optional[str] = None
