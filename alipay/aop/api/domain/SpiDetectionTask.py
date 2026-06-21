#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpiDetectionTask(AlipayModel):
    content: Optional[str] = None
    data_id: Optional[str] = None
