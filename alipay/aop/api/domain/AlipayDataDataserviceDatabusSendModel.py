#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceDatabusSendModel(AlipayModel):
    event_code: Optional[str] = None
    event_payload: Optional[str] = None
    payload_class: Optional[str] = None
    topic: Optional[str] = None
