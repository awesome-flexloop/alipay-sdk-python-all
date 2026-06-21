#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheThirteen import RainyComplexTypesTheThirteen
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceSchemthirtyfifthRainystestQueryModel(AlipayModel):
    demo_ref: Optional[RainyComplexTypesTheThirteen] = None
    demo_str_1: Optional[str] = None
    demo_str_2: Optional[str] = None
