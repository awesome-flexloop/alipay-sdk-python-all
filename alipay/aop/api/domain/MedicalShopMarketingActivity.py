#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalShopMarketingActivityRule import MedicalShopMarketingActivityRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalShopMarketingActivity(AlipayModel):
    activity_rule: Optional[List[MedicalShopMarketingActivityRule]] = None
    activity_type: Optional[str] = None
    end_time: Optional[str] = None
    start_time: Optional[str] = None
