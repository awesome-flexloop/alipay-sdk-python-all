#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpSceneTradeConsultModel(AlipayModel):
    apply_amount: Optional[str] = None
    biz_ext_param: Optional[str] = None
    customer_rating_no: Optional[str] = None
    out_order_no: Optional[str] = None
    product_code: Optional[str] = None
