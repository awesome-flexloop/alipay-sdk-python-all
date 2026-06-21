#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsApplyProductCoverageDTO(AlipayModel):
    effective_end_time: Optional[str] = None
    effective_start_time: Optional[str] = None
    period: Optional[str] = None
