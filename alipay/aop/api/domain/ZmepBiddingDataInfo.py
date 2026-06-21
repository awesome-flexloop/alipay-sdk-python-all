#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ZmepBiddingInfo import ZmepBiddingInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmepBiddingDataInfo(AlipayModel):
    hits: Optional[List[ZmepBiddingInfo]] = None
    total: Optional[str] = None
