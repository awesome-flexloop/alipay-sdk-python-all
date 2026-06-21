#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VcpCalcCondition import VcpCalcCondition
from alipay.aop.api.domain.VcpCalcFormula import VcpCalcFormula
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VcpCalcRule(AlipayModel):
    calc_condition: Optional[VcpCalcCondition] = None
    calc_formula: Optional[VcpCalcFormula] = None
