#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FundAuthFreezeInfoDTO(AlipayModel):
    category_id: Optional[str] = None
    freeze_notify_url: Optional[str] = None
    payee_user_id: Optional[str] = None
    risk_assessment_price: Optional[str] = None
    zm_service_id: Optional[str] = None
