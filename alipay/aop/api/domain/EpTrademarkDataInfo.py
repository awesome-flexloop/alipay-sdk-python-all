#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpTrademarkInfo import EpTrademarkInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpTrademarkDataInfo(AlipayModel):
    hits: Optional[List[EpTrademarkInfo]] = None
    total: Optional[str] = None
