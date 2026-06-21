#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MpcLogisticsDetail import MpcLogisticsDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcLogisticsOrderResult(AlipayModel):
    logistics_company_code: Optional[str] = None
    logistics_company_name: Optional[str] = None
    logistics_detail_list: Optional[List[MpcLogisticsDetail]] = None
    mail_no: Optional[str] = None
