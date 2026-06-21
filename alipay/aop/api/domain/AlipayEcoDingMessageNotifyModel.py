#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoDingMessageNotifyModel(AlipayModel):
    at_mobiles: Optional[str] = None
    content: Optional[str] = None
    ding_token: Optional[str] = None
