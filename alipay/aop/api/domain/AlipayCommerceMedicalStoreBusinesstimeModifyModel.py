#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessDateDTO import BusinessDateDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalStoreBusinesstimeModifyModel(AlipayModel):
    business_dates: Optional[List[BusinessDateDTO]] = None
    store_code: Optional[str] = None
