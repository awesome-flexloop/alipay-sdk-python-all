#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PolicyBizData(AlipayModel):
    channel_user_tag: Optional[str] = None
    entrance: Optional[str] = None
    source: Optional[str] = None
