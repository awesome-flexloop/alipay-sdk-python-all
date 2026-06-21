#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ZmepTaxViolationInfo import ZmepTaxViolationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmepTaxViolationDataInfo(AlipayModel):
    hits: Optional[List[ZmepTaxViolationInfo]] = None
    total: Optional[str] = None
