#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PoimAddressQueryOpenapiResult import PoimAddressQueryOpenapiResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PoimInfoQueryOpenapiResult(AlipayModel):
    area_info: Optional[PoimAddressQueryOpenapiResult] = None
    poim_id: Optional[str] = None
    poim_name: Optional[str] = None
    scenic_id: Optional[str] = None
