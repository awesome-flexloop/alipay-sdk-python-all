#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingIotBoothQueryModel(AlipayModel):
    api_version: Optional[str] = None
    app_info: Optional[str] = None
    bar_code: Optional[str] = None
    dynamic_id_type: Optional[str] = None
    ftoken: Optional[str] = None
    merchant_plan_id: Optional[str] = None
    space_code: Optional[str] = None
    trade_no: Optional[str] = None
