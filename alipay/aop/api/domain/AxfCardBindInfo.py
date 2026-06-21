#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AxfCardBindInfo(AlipayModel):
    bind_card_status: Optional[str] = None
    bind_user_name: Optional[str] = None
    bind_user_phone: Optional[str] = None
