#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LngAndLatParam import LngAndLatParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SiteSelectionParam(AlipayModel):
    city_code: Optional[str] = None
    date_from: Optional[str] = None
    date_to: Optional[str] = None
    index_list: Optional[str] = None
    lng_lat_list: Optional[List[LngAndLatParam]] = None
    min_parking_period: Optional[str] = None
    params: Optional[str] = None
    parking_days: Optional[str] = None
    service_fee: Optional[str] = None
