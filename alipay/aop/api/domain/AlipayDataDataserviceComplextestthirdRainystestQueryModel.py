#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheFourth import RainyComplexTypesTheFourth
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceComplextestthirdRainystestQueryModel(AlipayModel):
    complex_type: Optional[RainyComplexTypesTheFourth] = None
