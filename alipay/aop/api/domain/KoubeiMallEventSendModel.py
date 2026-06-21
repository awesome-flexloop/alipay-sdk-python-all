#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMallEventSendModel(AlipayModel):
    biz_id: Optional[str] = None
    data: Optional[str] = None
    event_code: Optional[str] = None
    product_code: Optional[str] = None
