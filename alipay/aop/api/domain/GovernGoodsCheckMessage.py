#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GovernGoodsCheckMessage(AlipayModel):
    merchant_id: Optional[str] = None
    need_grovern_point: Optional[str] = None
    result: Optional[str] = None
    type: Optional[str] = None
