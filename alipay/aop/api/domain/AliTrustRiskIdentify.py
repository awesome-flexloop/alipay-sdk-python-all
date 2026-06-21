#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ZhimaRiskDetail import ZhimaRiskDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AliTrustRiskIdentify(AlipayModel):
    details: Optional[List[ZhimaRiskDetail]] = None
    is_risk: Optional[str] = None
    risk_tag: Optional[str] = None
