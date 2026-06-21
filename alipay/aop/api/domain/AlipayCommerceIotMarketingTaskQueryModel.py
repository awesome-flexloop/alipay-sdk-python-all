#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotMarketingTaskQueryModel(AlipayModel):
    page_number: Optional[str] = None
    page_size: Optional[str] = None
    plan_id: Optional[str] = None
    template_id: Optional[str] = None
