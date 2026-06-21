#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.StoreInfo import StoreInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelFliggyStoreModifyModel(AlipayModel):
    code: Optional[str] = None
    data: Optional[StoreInfo] = None
    message: Optional[str] = None
    success: Optional[str] = None
