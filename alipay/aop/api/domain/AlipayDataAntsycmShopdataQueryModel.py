#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAntsycmShopdataQueryModel(AlipayModel):
    account_pid: Optional[str] = None
    ant_poi: Optional[str] = None
    business_code: Optional[str] = None
    city_name: Optional[str] = None
    county_name: Optional[str] = None
    gaode_poi: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    partner_id: Optional[str] = None
    province_name: Optional[str] = None
    score_type: Optional[str] = None
    shop_address: Optional[str] = None
    shop_name: Optional[str] = None
    task_id: Optional[str] = None
