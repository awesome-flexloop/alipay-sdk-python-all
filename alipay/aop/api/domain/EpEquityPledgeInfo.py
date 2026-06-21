#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpEquityPledgeInfo(AlipayModel):
    czbd: Optional[str] = None
    czgqe: Optional[str] = None
    czr: Optional[str] = None
    dj_time: Optional[str] = None
    djbh: Optional[str] = None
    issue_date: Optional[str] = None
    status: Optional[str] = None
    zqr: Optional[str] = None
