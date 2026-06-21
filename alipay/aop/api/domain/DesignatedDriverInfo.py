#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DesignatedDriverInfo(AlipayModel):
    concat_phone: Optional[str] = None
    contact_phone: Optional[str] = None
    distance: Optional[str] = None
    driver_id: Optional[str] = None
    driver_name: Optional[str] = None
    driving_years: Optional[str] = None
    head_img: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    real_name: Optional[str] = None
    service_times: Optional[str] = None
    star_lever: Optional[str] = None
