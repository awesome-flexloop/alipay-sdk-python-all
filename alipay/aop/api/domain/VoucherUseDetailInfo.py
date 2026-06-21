#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherUseDetailInfo(AlipayModel):
    voucher_use_amount: Optional[str] = None
    voucher_use_times: Optional[str] = None
