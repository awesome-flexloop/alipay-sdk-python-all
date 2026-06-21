#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIndustryPromoConsultModel(AlipayModel):
    industry_scene: Optional[str] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    partner_code: Optional[str] = None
    sub_merchant_id: Optional[str] = None
    user_id: Optional[str] = None
