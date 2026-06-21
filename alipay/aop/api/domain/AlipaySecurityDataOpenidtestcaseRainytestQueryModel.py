#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RainyComplexTypesTheThird import RainyComplexTypesTheThird
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataOpenidtestcaseRainytestQueryModel(AlipayModel):
    demo: Optional[str] = None
    demo_price: Optional[str] = None
    open_id: Optional[str] = None
    openid_complex: Optional[RainyComplexTypesTheThird] = None
    user_id: Optional[str] = None
