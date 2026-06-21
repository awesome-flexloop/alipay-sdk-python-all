#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlarmCompareRule import AlarmCompareRule
from alipay.aop.api.domain.AlarmFunctionFilter import AlarmFunctionFilter
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlarmTrigger(AlipayModel):
    aggregator: Optional[str] = None
    aggregator_range: Optional[str] = None
    compare_rules: Optional[List[AlarmCompareRule]] = None
    condition_type: Optional[str] = None
    function_filters: Optional[List[AlarmFunctionFilter]] = None
    metric: Optional[str] = None
    product: Optional[str] = None
    product_operate: Optional[str] = None
    step_num: Optional[str] = None
    zero_fill: Optional[str] = None
