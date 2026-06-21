#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAntsycmCrowserviceQueryModel(AlipayModel):
    business_code: Optional[str] = None
    partner_id: Optional[str] = None
    service_id: Optional[str] = None
    service_type: Optional[str] = None
    user_sign: Optional[str] = None
    user_sign_type: Optional[str] = None
