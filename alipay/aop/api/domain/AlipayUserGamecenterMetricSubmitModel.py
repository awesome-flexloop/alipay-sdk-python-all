#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserGamecenterMetricSubmitModel(AlipayModel):
    metric_content: Optional[str] = None
    metric_date: Optional[str] = None
