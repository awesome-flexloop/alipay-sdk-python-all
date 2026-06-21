#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConditionEntry import ConditionEntry
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MultiDimAuthAmountQuery(AlipayModel):
    auth_biz_type: Optional[str] = None
    dim_conditions: Optional[List[ConditionEntry]] = None
    package_code: Optional[str] = None
