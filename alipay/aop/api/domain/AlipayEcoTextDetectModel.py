#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SpiDetectionTask import SpiDetectionTask
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoTextDetectModel(AlipayModel):
    task: Optional[List[SpiDetectionTask]] = None
