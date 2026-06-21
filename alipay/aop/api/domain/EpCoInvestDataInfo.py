#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpCoInvestInfo import EpCoInvestInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpCoInvestDataInfo(AlipayModel):
    hits: Optional[List[EpCoInvestInfo]] = None
    total: Optional[str] = None
