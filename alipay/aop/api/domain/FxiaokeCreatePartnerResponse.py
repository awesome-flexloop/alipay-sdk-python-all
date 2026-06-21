#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FxiaokeCreatePartnerResponse(AlipayModel):
    bid: Optional[str] = None
    intertrade_ou_code: Optional[str] = None
    intertrade_type: Optional[str] = None
