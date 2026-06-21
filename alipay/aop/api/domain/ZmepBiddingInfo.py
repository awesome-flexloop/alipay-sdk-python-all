#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ZmepBiddingTargetInfo import ZmepBiddingTargetInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmepBiddingInfo(AlipayModel):
    agency_organization: Optional[str] = None
    bid_winner: Optional[List[ZmepBiddingTargetInfo]] = None
    body: Optional[str] = None
    candidate: Optional[List[ZmepBiddingTargetInfo]] = None
    gglx: Optional[str] = None
    publish_time: Optional[str] = None
    purchasing_agent: Optional[str] = None
    region: Optional[str] = None
    role: Optional[str] = None
    title: Optional[str] = None
    xmbh: Optional[str] = None
