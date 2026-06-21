#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SendVoucherInfoResult(AlipayModel):
    merchant_order_url: Optional[str] = None
    voucher_code: Optional[str] = None
    voucher_code_url: Optional[str] = None
