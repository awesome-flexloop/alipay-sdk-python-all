#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpecialtyDiseasePackage(AlipayModel):
    fulfillment_valid_days: Optional[str] = None
    service_package_desc: Optional[str] = None
    service_package_id: Optional[str] = None
    service_package_name: Optional[str] = None
    service_package_price: Optional[str] = None
