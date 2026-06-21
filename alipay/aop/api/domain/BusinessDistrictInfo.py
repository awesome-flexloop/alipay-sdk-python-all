#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessDistrictInfo(AlipayModel):
    bindable: Optional[str] = None
    business_district_id: Optional[str] = None
    business_district_name: Optional[str] = None
    unbindable_error_code: Optional[str] = None
    unbindable_error_msg: Optional[str] = None
