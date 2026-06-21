#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiserviceCloudbusTimeodGetModel(AlipayModel):
    app_version: Optional[str] = None
    city_code: Optional[str] = None
    date_type: Optional[str] = None
    dest_geo: Optional[str] = None
    end_date: Optional[str] = None
    origin_geo_hashs: Optional[str] = None
    partner_id: Optional[str] = None
    start_date: Optional[str] = None
