#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.InstalmentPlanTuitionDTO import InstalmentPlanTuitionDTO
from alipay.aop.api.domain.RechargeOrderTuitionDTO import RechargeOrderTuitionDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstalmentPlanDetailTuitionDTO(AlipayModel):
    plan: Optional[InstalmentPlanTuitionDTO] = None
    recharge_order: Optional[RechargeOrderTuitionDTO] = None
