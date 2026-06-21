#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessTime import BusinessTime
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceBusinessHours(AlipayModel):
    business_date: Optional[str] = None
    business_time: Optional[List[BusinessTime]] = None
