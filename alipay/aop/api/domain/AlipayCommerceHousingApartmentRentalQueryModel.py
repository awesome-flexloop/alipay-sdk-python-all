#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHousingApartmentRentalQueryModel(AlipayModel):
    apartment_house_id: Optional[str] = None
    external_id: Optional[str] = None
