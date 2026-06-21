#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommunityBasicInfo(AlipayModel):
    building_type: Optional[str] = None
    complete_date: Optional[str] = None
    development_enterprise: Optional[str] = None
    electricity_type: Optional[str] = None
    gas_cost: Optional[str] = None
    greening_rate: Optional[str] = None
    heating_cost: Optional[str] = None
    heating_type: Optional[str] = None
    management_company: Optional[str] = None
    management_mobile: Optional[str] = None
    parking_cost: Optional[str] = None
    parking_number: Optional[str] = None
    plot_ratio: Optional[str] = None
    police_station_mobile: Optional[str] = None
    police_station_name: Optional[str] = None
    transaction_ownership: Optional[str] = None
    water_type: Optional[str] = None
