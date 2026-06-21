#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Terminal import Terminal
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenStsTokenGetModel(AlipayModel):
    security_token: Optional[str] = None
    terminal: Optional[Terminal] = None
