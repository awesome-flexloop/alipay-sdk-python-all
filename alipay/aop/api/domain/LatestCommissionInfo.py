#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LatestCommissionInfo(AlipayModel):
    latest_rate: Optional[str] = None
    latest_status: Optional[str] = None
