#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VoucherDeductThresholdInfo import VoucherDeductThresholdInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiscountVoucherInfo(AlipayModel):
    ceiling_amount: Optional[str] = None
    discount: Optional[str] = None
    floor_amount: Optional[str] = None
    voucher_deduct_threshold_info: Optional[VoucherDeductThresholdInfo] = None
