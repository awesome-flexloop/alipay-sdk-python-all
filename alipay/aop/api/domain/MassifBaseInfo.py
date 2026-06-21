#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MassifBaseInfo(AlipayModel):
    city: Optional[str] = None
    county: Optional[str] = None
    land_area: Optional[str] = None
    land_name: Optional[str] = None
    lbs: Optional[str] = None
    massif_id: Optional[str] = None
    plant_category: Optional[str] = None
    plant_crop: Optional[str] = None
    province: Optional[str] = None
