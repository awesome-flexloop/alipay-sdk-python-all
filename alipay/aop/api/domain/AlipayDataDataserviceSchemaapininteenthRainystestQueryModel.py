#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheNinth import RainyComplexTypesTheNinth
from alipay.aop.api.domain.RainysComplexRefSeventh import RainysComplexRefSeventh
from alipay.aop.api.domain.RainysComplexRefSixth import RainysComplexRefSixth
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceSchemaapininteenthRainystestQueryModel(AlipayModel):
    demo_object_1: Optional[RainysComplexRefSixth] = None
    demo_strong: Optional[RainyComplexTypesTheNinth] = None
    demo_weak: Optional[RainysComplexRefSeventh] = None
