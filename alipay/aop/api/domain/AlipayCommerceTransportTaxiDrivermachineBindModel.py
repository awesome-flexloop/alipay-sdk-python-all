#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GPSLocationInfo import GPSLocationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTaxiDrivermachineBindModel(AlipayModel):
    car_no: Optional[str] = None
    city_code: Optional[str] = None
    driver_open_id: Optional[str] = None
    driver_user_id: Optional[str] = None
    gmt_signin: Optional[str] = None
    location_info: Optional[GPSLocationInfo] = None
    machine_sn: Optional[str] = None
    machine_supplier_id: Optional[str] = None
    request_id: Optional[str] = None
