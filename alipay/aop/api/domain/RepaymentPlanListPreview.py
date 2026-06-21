#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RepaymemtPlanPreview import RepaymemtPlanPreview
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RepaymentPlanListPreview(AlipayModel):
    repay_plan_detail_list: Optional[List[RepaymemtPlanPreview]] = None
    total_amt: Optional[str] = None
    total_deduct_int_amt: Optional[str] = None
    total_initial_int_amt: Optional[str] = None
    total_int_amt: Optional[str] = None
    total_prin_amt: Optional[str] = None
    total_serv_amt: Optional[str] = None
