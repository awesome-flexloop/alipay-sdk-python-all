#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreditPerformancePlanDetailOpen import CreditPerformancePlanDetailOpen
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditBusinessPlanModifyModel(AlipayModel):
    biz_no: Optional[str] = None
    operate_type: Optional[str] = None
    out_request_no: Optional[str] = None
    plan_details: Optional[List[CreditPerformancePlanDetailOpen]] = None
    product_code: Optional[str] = None
