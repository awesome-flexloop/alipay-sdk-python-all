#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIndustryProxyUseModel(AlipayModel):
    industry_event: Optional[str] = None
    industry_request: Optional[str] = None
    industry_scene: Optional[str] = None
    open_id: Optional[str] = None
    sys_service_provider_id: Optional[str] = None
    user_id: Optional[str] = None
