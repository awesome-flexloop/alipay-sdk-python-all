#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BsBrandPlanDetail import BsBrandPlanDetail
from alipay.aop.api.domain.BsSupplyInfo import BsSupplyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BsEnrollablePlan(AlipayModel):
    plan_detail: Optional[BsBrandPlanDetail] = None
    supply_info_list: Optional[List[BsSupplyInfo]] = None
