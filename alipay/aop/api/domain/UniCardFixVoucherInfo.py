#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UniCardFixVoucherInfo(AlipayModel):
    activity_id: Optional[str] = None
    amount: Optional[str] = None
    floor_amount: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_status: Optional[str] = None
