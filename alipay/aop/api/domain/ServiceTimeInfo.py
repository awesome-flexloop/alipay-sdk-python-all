#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceTimeInfo(AlipayModel):
    advance_time: Optional[str] = None
    time_nodes: Optional[str] = None
