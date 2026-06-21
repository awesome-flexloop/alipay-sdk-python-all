#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MeasureUnitVO import MeasureUnitVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MeasureUnitInfoVO(AlipayModel):
    module_id: Optional[str] = None
    units: Optional[List[MeasureUnitVO]] = None
