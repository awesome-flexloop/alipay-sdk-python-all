#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CampaignExtInfo(AlipayModel):
    interval_time: Optional[str] = None
    month_limit: Optional[str] = None
    threshold: Optional[str] = None
