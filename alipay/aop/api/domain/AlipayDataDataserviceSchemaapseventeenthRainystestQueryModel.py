#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainysComplexRefFirst import RainysComplexRefFirst
from alipay.aop.api.domain.RainysComplexRefSecond import RainysComplexRefSecond
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceSchemaapseventeenthRainystestQueryModel(AlipayModel):
    demo_ref: Optional[RainysComplexRefFirst] = None
    demo_weak_ref: Optional[RainysComplexRefSecond] = None
