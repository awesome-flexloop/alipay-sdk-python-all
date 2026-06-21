#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeUserRiskConsultModel(AlipayModel):
    apply_amount: Optional[str] = None
    biz_action: Optional[str] = None
    category_code: Optional[str] = None
    credit_scene: Optional[str] = None
    ext: Optional[str] = None
    out_order_no: Optional[str] = None
    product_code: Optional[str] = None
    risk_info: Optional[str] = None
