#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingToolFengdieSitesConfirmModel(AlipayModel):
    activity_id: Optional[str] = None
    offline_time: Optional[str] = None
    operator: Optional[str] = None
    space_id: Optional[str] = None
    status: Optional[str] = None
