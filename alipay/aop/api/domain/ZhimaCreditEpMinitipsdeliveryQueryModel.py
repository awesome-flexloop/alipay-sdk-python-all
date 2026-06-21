#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpMinitipsdeliveryQueryModel(AlipayModel):
    hhh: Optional[str] = None
    xx: Optional[str] = None
    xx_open_id: Optional[str] = None
