#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataDatabusSendModel(AlipayModel):
    security_content: Optional[str] = None
    security_sign: Optional[str] = None
