#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TourPackageInfoDTO(AlipayModel):
    departure_time: Optional[str] = None
    identity_card: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    population: Optional[str] = None
    return_time: Optional[str] = None
