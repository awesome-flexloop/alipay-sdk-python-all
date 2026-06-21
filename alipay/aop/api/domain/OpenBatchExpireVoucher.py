#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenBatchExpireVoucher(AlipayModel):
    available_aount: Optional[str] = None
    available_count: Optional[str] = None
    expire_amount: Optional[str] = None
    voucher_id: Optional[str] = None
