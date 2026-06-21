#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryCareertrainingOrginfoModifyModel(AlipayModel):
    address: Optional[str] = None
    description: Optional[str] = None
    index_link: Optional[str] = None
    latitude: Optional[str] = None
    logo: Optional[str] = None
    longitude: Optional[str] = None
    name: Optional[str] = None
    phone_no: Optional[str] = None
    type: Optional[str] = None
