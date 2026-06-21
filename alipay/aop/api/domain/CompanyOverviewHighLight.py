#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyOverviewHighLight(AlipayModel):
    high_light_text: Optional[str] = None
