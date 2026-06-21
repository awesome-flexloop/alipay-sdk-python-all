#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingIotMerchantplanCreateormodifyModel(AlipayModel):
    action: Optional[str] = None
    end_time: Optional[str] = None
    merchant_plan_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    mini_app_page: Optional[str] = None
    plan_id: Optional[str] = None
    resource_content: Optional[str] = None
    resource_type: Optional[str] = None
    space_code: Optional[str] = None
    start_time: Optional[str] = None
