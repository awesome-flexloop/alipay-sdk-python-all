#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiUserMailInfoOrder(AlipayModel):
    city: Optional[str] = None
    country: Optional[str] = None
    county_district: Optional[str] = None
    default_flag: Optional[str] = None
    detail_address: Optional[str] = None
    email: Optional[str] = None
    ip_role_id: Optional[str] = None
    name: Optional[str] = None
    province: Optional[str] = None
    street: Optional[str] = None
    telephone: Optional[str] = None
