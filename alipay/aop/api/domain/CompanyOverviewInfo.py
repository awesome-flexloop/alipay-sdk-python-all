#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CompanyOverviewLineInfo import CompanyOverviewLineInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CompanyOverviewInfo(AlipayModel):
    assets: Optional[List[CompanyOverviewLineInfo]] = None
    background: Optional[List[CompanyOverviewLineInfo]] = None
    evaluate: Optional[List[CompanyOverviewLineInfo]] = None
    financing: Optional[List[CompanyOverviewLineInfo]] = None
    management: Optional[List[CompanyOverviewLineInfo]] = None
    risk: Optional[List[CompanyOverviewLineInfo]] = None
