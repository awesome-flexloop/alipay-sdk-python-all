#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainysComplexRefFifth import RainysComplexRefFifth
from alipay.aop.api.domain.RainysComplexRefForth import RainysComplexRefForth
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceSchemaapieighteenthRainystestQueryModel(AlipayModel):
    demo_object_1: Optional[RainysComplexRefForth] = None
    demo_weak: Optional[RainysComplexRefFifth] = None
