#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TourPackageInfoDTO import TourPackageInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TourInfoDTO(AlipayModel):
    from_location: Optional[str] = None
    package_info: Optional[TourPackageInfoDTO] = None
    to_location: Optional[str] = None
