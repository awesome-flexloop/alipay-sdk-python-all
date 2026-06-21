#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheEighth import RainyComplexTypesTheEighth
from alipay.aop.api.domain.RainysComplexRefThird import RainysComplexRefThird
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceSchemaapisixteenthRainystestQueryModel(AlipayModel):
    demo_object: Optional[RainysComplexRefThird] = None
    demo_weak: Optional[RainyComplexTypesTheEighth] = None
