#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentCommercialDemoInitSendModel(AlipayModel):
    appid: Optional[str] = None
    biztoken: Optional[str] = None
    msgid: Optional[str] = None
    timestamp_ms: Optional[str] = None
