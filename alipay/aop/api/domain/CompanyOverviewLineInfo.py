#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CompanyOverviewHighLight import CompanyOverviewHighLight
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyOverviewLineInfo(AlipayModel):
    content: Optional[str] = None
    high_light_model_list: Optional[List[CompanyOverviewHighLight]] = None
