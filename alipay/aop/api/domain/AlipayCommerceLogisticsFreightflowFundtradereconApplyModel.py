#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowFundtradereconApplyModel(AlipayModel):
    biz_no: Optional[str] = None
    logistics_code: Optional[str] = None
    mode: Optional[str] = None
    mybank_app_id: Optional[str] = None
    partner_id: Optional[str] = None
    query_date: Optional[str] = None
    query_type: Optional[str] = None
