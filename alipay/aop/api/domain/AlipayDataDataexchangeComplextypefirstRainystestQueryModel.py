#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesRefWeakFirst import RainyComplexTypesRefWeakFirst
from alipay.aop.api.domain.RainyComplexTypesTheFirst import RainyComplexTypesTheFirst
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataexchangeComplextypefirstRainystestQueryModel(AlipayModel):
    complex_type_01: Optional[RainyComplexTypesRefWeakFirst] = None
    complex_type_02: Optional[RainyComplexTypesTheFirst] = None
