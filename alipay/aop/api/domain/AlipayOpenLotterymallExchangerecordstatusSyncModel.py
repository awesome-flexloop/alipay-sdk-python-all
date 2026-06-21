#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenLotterymallExchangerecordstatusSyncModel(AlipayModel):
    env: Optional[str] = None
    extinfo: Optional[str] = None
    mallexchangerecordid: Optional[str] = None
    now: Optional[str] = None
    outbizid: Optional[str] = None
    target: Optional[str] = None
