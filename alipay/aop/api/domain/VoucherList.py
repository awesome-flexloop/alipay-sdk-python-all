#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherList(AlipayModel):
    camp_id: Optional[str] = None
    prize_id: Optional[str] = None
    status: Optional[str] = None
    voucher_amount: Optional[str] = None
    voucher_id: Optional[str] = None
