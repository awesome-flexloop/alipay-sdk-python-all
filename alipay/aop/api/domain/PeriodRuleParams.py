#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SceneRuleParams import SceneRuleParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PeriodRuleParams(AlipayModel):
    execute_time: Optional[str] = None
    period: Optional[str] = None
    period_type: Optional[str] = None
    scene_rule_params: Optional[SceneRuleParams] = None
    single_amount: Optional[str] = None
    total_amount: Optional[str] = None
    total_payments: Optional[str] = None
