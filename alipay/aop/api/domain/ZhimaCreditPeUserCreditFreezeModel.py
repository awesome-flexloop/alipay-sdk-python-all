#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreditFreezeSubOrder import CreditFreezeSubOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeUserCreditFreezeModel(AlipayModel):
    buyer_id: Optional[str] = None
    category_code: Optional[str] = None
    credit_scene: Optional[str] = None
    ext_info: Optional[str] = None
    out_order_no: Optional[str] = None
    out_request_no: Optional[str] = None
    risk_info: Optional[str] = None
    seller_id: Optional[str] = None
    sub_order_info: Optional[List[CreditFreezeSubOrder]] = None
    total_credit_amount: Optional[str] = None
