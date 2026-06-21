#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AreaCode import AreaCode
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoLogisticsExpressNonserviceModifyModel(AlipayModel):
    area_codes: Optional[List[AreaCode]] = None
    logis_merch_code: Optional[str] = None
