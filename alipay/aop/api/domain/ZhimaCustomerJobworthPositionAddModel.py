#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JobWorthPositionInfo import JobWorthPositionInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerJobworthPositionAddModel(AlipayModel):
    jobworth_position_info: Optional[JobWorthPositionInfo] = None
