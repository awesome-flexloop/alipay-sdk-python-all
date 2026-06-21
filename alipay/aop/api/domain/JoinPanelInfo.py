#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JoinPanelInfo(AlipayModel):
    button_text: Optional[str] = None
    color: Optional[str] = None
    extra_text: Optional[str] = None
    side: Optional[str] = None
