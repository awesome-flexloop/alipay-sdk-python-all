#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleSolAssessInfo(AlipayModel):
    assess_amount: Optional[str] = None
    assess_amount_max: Optional[str] = None
    assess_amount_min: Optional[str] = None
    estimate_result_id: Optional[str] = None
    order_source_app_id: Optional[str] = None
    pre_assess_amount: Optional[str] = None
    product_code: Optional[str] = None
