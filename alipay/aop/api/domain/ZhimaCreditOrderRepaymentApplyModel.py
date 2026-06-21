#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditOrderRepaymentApplyModel(AlipayModel):
    action_type: Optional[str] = None
    category: Optional[str] = None
    open_id: Optional[str] = None
    order_info: Optional[str] = None
    out_order_no: Optional[str] = None
    repay_amount: Optional[str] = None
    repay_proof: Optional[str] = None
    user_id: Optional[str] = None
