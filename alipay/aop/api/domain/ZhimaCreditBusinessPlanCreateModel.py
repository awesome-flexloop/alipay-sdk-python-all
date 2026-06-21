#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditPerformancePlanInfoOpen import CreditPerformancePlanInfoOpen
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditBusinessPlanCreateModel(AlipayModel):
    out_order_no: Optional[str] = None
    plan_info: Optional[CreditPerformancePlanInfoOpen] = None
    plan_mode: Optional[str] = None
    plan_sub_mode: Optional[str] = None
    plan_type: Optional[str] = None
    product_code: Optional[str] = None
    zm_service_id: Optional[str] = None
