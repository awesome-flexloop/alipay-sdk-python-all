#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BoxBusinessDistrictInfo(AlipayModel):
    app_name: Optional[str] = None
    business_district_id: Optional[str] = None
    business_district_name: Optional[str] = None
    relate_appid: Optional[str] = None
    service_code: Optional[str] = None
