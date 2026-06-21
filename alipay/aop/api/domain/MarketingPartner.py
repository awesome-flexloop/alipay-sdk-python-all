#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MarketingPartner(AlipayModel):
    industry_plan_id: Optional[str] = None
    merchant_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    type: Optional[str] = None
