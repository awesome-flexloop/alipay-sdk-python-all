#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HealthHistory import HealthHistory
from alipay.aop.api.domain.HealthReport import HealthReport
from alipay.aop.api.domain.HealthcareData import HealthcareData
from alipay.aop.api.domain.Userbase import Userbase
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContentData(AlipayModel):
    health_history: Optional[HealthHistory] = None
    health_report_list: Optional[List[HealthReport]] = None
    user_folder: Optional[HealthcareData] = None
    userbase: Optional[Userbase] = None
