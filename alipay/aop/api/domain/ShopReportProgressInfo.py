#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopReportProgressInfo(AlipayModel):
    current_stage: Optional[str] = None
    current_stage_status: Optional[str] = None
    description: Optional[str] = None
    report_result: Optional[str] = None
    shop_id: Optional[str] = None
