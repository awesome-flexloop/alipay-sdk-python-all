#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtraInfo import ExtraInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIndustryServiceSubmitModel(AlipayModel):
    extra_info: Optional[List[ExtraInfo]] = None
    industry_info: Optional[str] = None
    out_service_code: Optional[str] = None
    service_action: Optional[str] = None
    service_description: Optional[str] = None
    service_name: Optional[str] = None
    service_type: Optional[str] = None
    service_url: Optional[str] = None
