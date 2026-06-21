#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHousingHouseOnlineModel(AlipayModel):
    house_source: Optional[str] = None
    housing_id: Optional[str] = None
