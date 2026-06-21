#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCliveConnectCloseModel(AlipayModel):
    close_type: Optional[str] = None
    conversation_id: Optional[str] = None
    src: Optional[str] = None
    visitor_token: Optional[str] = None
