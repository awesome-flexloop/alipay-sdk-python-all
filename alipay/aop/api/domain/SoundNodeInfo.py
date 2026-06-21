#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SoundNodeInfo(AlipayModel):
    node_desc: Optional[str] = None
    node_time: Optional[str] = None
