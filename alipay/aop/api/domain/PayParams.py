#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayParams(AlipayModel):
    async_type: Optional[str] = None
    retry_type: Optional[str] = None
