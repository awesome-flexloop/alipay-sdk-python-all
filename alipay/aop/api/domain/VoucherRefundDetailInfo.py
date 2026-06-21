#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherRefundDetailInfo(AlipayModel):
    voucher_refund_amount: Optional[str] = None
    voucher_refund_use_times: Optional[str] = None
