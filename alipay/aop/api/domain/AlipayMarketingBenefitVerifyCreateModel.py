#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingBenefitVerifyCreateModel(AlipayModel):
    biz_no: Optional[str] = None
    call_back_url: Optional[str] = None
    publisher_user_id: Optional[str] = None
    risk_info: Optional[str] = None
    verify_scene: Optional[str] = None
