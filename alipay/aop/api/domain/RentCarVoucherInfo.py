#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentCarVoucherInfo(AlipayModel):
    amount: Optional[str] = None
    merchant_contribute: Optional[str] = None
    name: Optional[str] = None
    other_contribute: Optional[str] = None
    template_id: Optional[str] = None
    voucher_id: Optional[str] = None
