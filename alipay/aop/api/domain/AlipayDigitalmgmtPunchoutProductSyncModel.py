#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PunchoutAccessProductDTO import PunchoutAccessProductDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtPunchoutProductSyncModel(AlipayModel):
    access_product_dtos: Optional[List[PunchoutAccessProductDTO]] = None
