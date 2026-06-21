#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsUserTraceDTO(AlipayModel):
    action: Optional[str] = None
    ext_info: Optional[str] = None
    object: Optional[str] = None
    time: Optional[str] = None
    user_id: Optional[str] = None
