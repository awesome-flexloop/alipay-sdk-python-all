#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.StagePayPlanInfoVO import StagePayPlanInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StagePayPlanVO(AlipayModel):
    stage_no: Optional[str] = None
    stage_pay_plan_infos: Optional[List[StagePayPlanInfoVO]] = None
