#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotMarketingTaskCreateModel(AlipayModel):
    biz_tids: Optional[str] = None
    end_time: Optional[str] = None
    plan_name: Optional[str] = None
    priority: Optional[str] = None
    start_time: Optional[str] = None
    template_id: Optional[str] = None
