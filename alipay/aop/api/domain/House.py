#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HouseOwner import HouseOwner
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class House(AlipayModel):
    area_code: Optional[str] = None
    built_year: Optional[str] = None
    house_owners: Optional[List[HouseOwner]] = None
    house_unit_codes: Optional[str] = None
    its_floor: Optional[str] = None
    land_cert_no: Optional[str] = None
    location: Optional[str] = None
    mortgaged: Optional[str] = None
    owner_ship_status: Optional[str] = None
    structure_area: Optional[str] = None
    structure_area_unit: Optional[str] = None
    total_floor: Optional[str] = None
