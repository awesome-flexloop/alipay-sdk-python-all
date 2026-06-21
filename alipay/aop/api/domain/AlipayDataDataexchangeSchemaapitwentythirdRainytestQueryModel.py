#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesRefWeakFifth import RainyComplexTypesRefWeakFifth
from alipay.aop.api.domain.RainyComplexTypesTheFourteen import RainyComplexTypesTheFourteen
from alipay.aop.api.domain.RainyComplexTypesTheFourteenOne import RainyComplexTypesTheFourteenOne
from alipay.aop.api.domain.RainyComplexTypesTheThirteen import RainyComplexTypesTheThirteen
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataexchangeSchemaapitwentythirdRainytestQueryModel(AlipayModel):
    demo: Optional[str] = None
    demo_ref: Optional[RainyComplexTypesRefWeakFifth] = None
    demo_strong_ref: Optional[RainyComplexTypesTheThirteen] = None
    demo_vv_ref: Optional[RainyComplexTypesTheFourteen] = None
    demo_wink_ref: Optional[RainyComplexTypesTheFourteenOne] = None
