#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheFirst import RainyComplexTypesTheFirst
from alipay.aop.api.domain.RainyComplexTypesTheSecond import RainyComplexTypesTheSecond
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataexchangeComplextypeRainysQueryModel(AlipayModel):
    references_test_a: Optional[RainyComplexTypesTheFirst] = None
    references_test_b: Optional[RainyComplexTypesTheSecond] = None
