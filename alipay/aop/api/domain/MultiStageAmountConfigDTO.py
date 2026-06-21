#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MultiStageAmountConfigDTO(AlipayModel):
    period_rent_amount: Optional[str] = None
    period_unit: Optional[str] = None
    period_unit_num: Optional[str] = None
