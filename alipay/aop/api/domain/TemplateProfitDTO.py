#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TemplateProfitDTO(AlipayModel):
    profit_pre_desc: Optional[str] = None
    profit_unit: Optional[str] = None
    profit_value: Optional[str] = None
