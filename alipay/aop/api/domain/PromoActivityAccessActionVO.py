#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoActivityAccessActionVO(AlipayModel):
    action_text: Optional[str] = None
    action_url: Optional[str] = None
