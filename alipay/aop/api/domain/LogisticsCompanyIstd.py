#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ServiceCodeIstd import ServiceCodeIstd
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LogisticsCompanyIstd(AlipayModel):
    logistics_code: Optional[str] = None
    service_codes: Optional[List[ServiceCodeIstd]] = None
