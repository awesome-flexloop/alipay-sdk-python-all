#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpInvestInfo import EpInvestInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpInvestDataInfo(AlipayModel):
    hits: Optional[List[EpInvestInfo]] = None
    total: Optional[str] = None
