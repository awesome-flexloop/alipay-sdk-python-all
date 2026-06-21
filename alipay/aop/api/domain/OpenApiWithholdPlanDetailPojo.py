#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiWithholdPlanDetailPojo(AlipayModel):
    period_no: Optional[str] = None
    to_repay_amount: Optional[str] = None
    withhold_date: Optional[str] = None
