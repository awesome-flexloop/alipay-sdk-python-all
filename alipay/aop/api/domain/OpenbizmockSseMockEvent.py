#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenbizmockSseMockEvent(AlipayModel):
    comment: Optional[str] = None
    data: Optional[str] = None
    event: Optional[str] = None
    id: Optional[str] = None
    repeat_count: Optional[str] = None
    wait_time: Optional[str] = None
