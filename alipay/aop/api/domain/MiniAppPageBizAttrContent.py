#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniAppPageBizAttrContent(AlipayModel):
    channel_id: Optional[str] = None
    payment_id: Optional[str] = None
    standard_id: Optional[str] = None
