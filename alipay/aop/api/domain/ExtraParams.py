#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExtraParams(AlipayModel):
    period: Optional[str] = None
    period_summary_info: Optional[str] = None
    quit_type: Optional[str] = None
    withhold_index: Optional[str] = None
