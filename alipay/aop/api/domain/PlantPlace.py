#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PlantPlace(AlipayModel):
    acreage: Optional[str] = None
    forest_id: Optional[str] = None
    forest_name: Optional[str] = None
    location: Optional[str] = None
    ngo_name: Optional[str] = None
    plant_time: Optional[str] = None
    region: Optional[str] = None
    tree_count: Optional[str] = None
