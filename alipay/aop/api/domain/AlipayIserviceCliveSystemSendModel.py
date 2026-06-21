#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCliveSystemSendModel(AlipayModel):
    content: Optional[str] = None
    conversation_id: Optional[str] = None
    src: Optional[str] = None
    visitor_id: Optional[str] = None
