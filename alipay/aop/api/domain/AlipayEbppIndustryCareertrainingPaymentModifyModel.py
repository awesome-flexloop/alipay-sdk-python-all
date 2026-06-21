#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCareertrainingPaymentModifyModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_id: Optional[str] = None
    biz_type: Optional[str] = None
    open_id: Optional[str] = None
    order_time: Optional[str] = None
    payment_amount: Optional[str] = None
    payment_time: Optional[str] = None
    payment_way: Optional[str] = None
    user_id: Optional[str] = None
