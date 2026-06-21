#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MsgContent(AlipayModel):
    content_timestamp: Optional[str] = None
    content_type: Optional[str] = None
