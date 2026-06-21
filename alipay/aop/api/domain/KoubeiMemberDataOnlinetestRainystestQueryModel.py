#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMemberDataOnlinetestRainystestQueryModel(AlipayModel):
    demo_case: Optional[str] = None
    demo_cs: Optional[str] = None
    demo_cs_2: Optional[str] = None
