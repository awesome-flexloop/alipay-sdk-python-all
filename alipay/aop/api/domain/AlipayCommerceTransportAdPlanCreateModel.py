#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AdPlan import AdPlan
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportAdPlanCreateModel(AlipayModel):
    ad_plan: Optional[AdPlan] = None
