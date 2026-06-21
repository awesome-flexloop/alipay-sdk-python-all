#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateBusinessServiceApplyModel(AlipayModel):
    campus_name: Optional[str] = None
    city_code: Optional[str] = None
    district_code: Optional[str] = None
    isv_name: Optional[str] = None
    isv_telephone: Optional[str] = None
    province_code: Optional[str] = None
    school_name: Optional[str] = None
    school_pid: Optional[str] = None
    school_property: Optional[str] = None
    school_std_code: Optional[str] = None
    school_type: Optional[str] = None
    smid: Optional[str] = None
