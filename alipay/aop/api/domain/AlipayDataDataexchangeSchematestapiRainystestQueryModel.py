#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RainyComplexTypesRefWeakFirst import RainyComplexTypesRefWeakFirst
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataexchangeSchematestapiRainystestQueryModel(AlipayModel):
    demo_ref: Optional[RainyComplexTypesRefWeakFirst] = None
    demo_ref_no: Optional[List[RainyComplexTypesRefWeakFirst]] = None
