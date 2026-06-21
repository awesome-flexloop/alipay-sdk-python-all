#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IsvLogisticsInfo(AlipayModel):
    express_company: Optional[str] = None
    express_company_bill_no: Optional[str] = None
