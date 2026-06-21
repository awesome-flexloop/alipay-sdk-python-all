#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmtcaftscvIndustrylogPrintModel(AlipayModel):
    business_type: Optional[str] = None
    log_content: Optional[str] = None
