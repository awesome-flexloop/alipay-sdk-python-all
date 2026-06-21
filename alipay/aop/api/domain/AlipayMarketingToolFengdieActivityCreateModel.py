#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FengdieActivityCreateData import FengdieActivityCreateData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingToolFengdieActivityCreateModel(AlipayModel):
    activity: Optional[FengdieActivityCreateData] = None
    template_id: Optional[str] = None
