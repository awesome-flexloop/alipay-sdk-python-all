#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RoboExtendInfo import RoboExtendInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FeeDetail(AlipayModel):
    amount: Optional[str] = None
    desc: Optional[str] = None
    extend_info: Optional[List[RoboExtendInfo]] = None
    type: Optional[str] = None
