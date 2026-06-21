#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KongsuTest(AlipayModel):
    json: Optional[str] = None
    s_open_id: Optional[str] = None
    sss: Optional[str] = None
