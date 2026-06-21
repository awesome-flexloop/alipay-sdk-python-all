#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradePaygrowthPayabilityQueryModel(AlipayModel):
    biz_identity: Optional[str] = None
    open_id: Optional[str] = None
    real_pay_amount: Optional[str] = None
    request_from: Optional[str] = None
    user_id: Optional[str] = None
