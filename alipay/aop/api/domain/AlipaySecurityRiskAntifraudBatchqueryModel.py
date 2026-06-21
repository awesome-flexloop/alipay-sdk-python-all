#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskAntifraudBatchqueryModel(AlipayModel):
    company_list: Optional[str] = None
    partner_name: Optional[str] = None
    staff_list: Optional[str] = None
