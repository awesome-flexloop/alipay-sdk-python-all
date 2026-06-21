#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FuelVoucherInfo(AlipayModel):
    activity_code: Optional[str] = None
    activity_type: Optional[str] = None
    alipay_amount: Optional[str] = None
    amount: Optional[str] = None
    merchant_amount: Optional[str] = None
    service_fee_discount: Optional[str] = None
    voucher_id: Optional[str] = None
