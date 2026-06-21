#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApartmentHouseModelDTO(AlipayModel):
    apartment_house_id: Optional[str] = None
    apartment_id: Optional[str] = None
    check_in_time: Optional[str] = None
    deposit: Optional[str] = None
    doorplate_number: Optional[str] = None
    external_id: Optional[str] = None
    has_private_bathroom: Optional[str] = None
    internal_area: Optional[str] = None
    name: Optional[str] = None
    orientation: Optional[str] = None
    payment_method: Optional[str] = None
    rent: Optional[str] = None
    rent_unit: Optional[str] = None
    status: Optional[str] = None
    verification_code: Optional[str] = None
