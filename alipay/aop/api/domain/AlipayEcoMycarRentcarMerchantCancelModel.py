#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarRentcarMerchantCancelModel(AlipayModel):
    cancel_reason: Optional[str] = None
    deduct_amount: Optional[str] = None
    open_id: Optional[str] = None
    out_order_no: Optional[str] = None
    user_id: Optional[str] = None
