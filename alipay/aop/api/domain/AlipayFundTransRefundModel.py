#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransRefundModel(AlipayModel):
    biz_scene: Optional[str] = None
    business_params: Optional[str] = None
    order_id: Optional[str] = None
    out_request_no: Optional[str] = None
    passback_params: Optional[str] = None
    product_code: Optional[str] = None
    refund_amount: Optional[str] = None
    remark: Optional[str] = None
