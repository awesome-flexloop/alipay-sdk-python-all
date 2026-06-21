#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RiskFinishLabel import RiskFinishLabel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskFinishInfo(AlipayModel):
    finish_label: Optional[List[RiskFinishLabel]] = None
    finish_type: Optional[str] = None
    task_id: Optional[str] = None
