#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Vouchers(AlipayModel):
    available_amount: Optional[str] = None
    gmt_active: Optional[str] = None
    gmt_expired: Optional[str] = None
    use_threshold: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_name: Optional[str] = None
