#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCityserviceUserPropertiesSendModel(AlipayModel):
    city_code: Optional[str] = None
    cud_type: Optional[str] = None
    industry_type: Optional[str] = None
    prop_type: Optional[str] = None
    prop_value: Optional[str] = None
    user_id: Optional[str] = None
