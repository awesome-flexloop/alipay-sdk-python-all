#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheFifteen import RainyComplexTypesTheFifteen
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceApitreefirstRainystestQueryModel(AlipayModel):
    demo_case: Optional[RainyComplexTypesTheFifteen] = None
