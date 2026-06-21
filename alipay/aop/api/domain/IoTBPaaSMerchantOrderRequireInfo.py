#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IoTBPaaSMerchantOrderRequireInfo(AlipayModel):
    content: Optional[str] = None
    name: Optional[str] = None
    valid: Optional[str] = None
