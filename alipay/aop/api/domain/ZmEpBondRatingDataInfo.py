#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ZmEpBondRatingInfo import ZmEpBondRatingInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmEpBondRatingDataInfo(AlipayModel):
    hits: Optional[List[ZmEpBondRatingInfo]] = None
    total: Optional[str] = None
