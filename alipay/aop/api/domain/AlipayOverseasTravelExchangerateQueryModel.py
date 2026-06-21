#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelExchangerateQueryModel(AlipayModel):
    country_code: Optional[str] = None
    currency: Optional[str] = None
    extend_param: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    user_id: Optional[str] = None
