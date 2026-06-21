#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JhjTestNew import JhjTestNew
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskJhjtestComplexddBatchqueryModel(AlipayModel):
    comple_a: Optional[JhjTestNew] = None
    regress: Optional[str] = None
