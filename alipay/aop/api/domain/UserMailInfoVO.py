#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserMailInfoVO(AlipayModel):
    address: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None
    county_district: Optional[str] = None
    detail_address: Optional[str] = None
    email: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    pid: Optional[str] = None
    province: Optional[str] = None
    street: Optional[str] = None
    telephone: Optional[str] = None
