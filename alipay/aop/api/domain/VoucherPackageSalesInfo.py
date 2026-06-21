#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherPackageSalesInfo(AlipayModel):
    budget: Optional[str] = None
    pay_channel: Optional[str] = None
    purchase_url: Optional[str] = None
    sale_count_limit_in_period: Optional[str] = None
    sale_period_limit: Optional[str] = None
    sale_price: Optional[str] = None
