#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeUserScenePreconsultModel(AlipayModel):
    apply_amount: Optional[str] = None
    buyer_id: Optional[str] = None
    category_code: Optional[str] = None
    credit_scene: Optional[str] = None
    ext_params: Optional[str] = None
    open_id: Optional[str] = None
    out_order_no: Optional[str] = None
    product_code: Optional[str] = None
    risk_info: Optional[str] = None
    seller_id: Optional[str] = None
