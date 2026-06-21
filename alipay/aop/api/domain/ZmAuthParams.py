#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmAuthParams(AlipayModel):
    buckle_app_id: Optional[str] = None
    buckle_merchant_id: Optional[str] = None
