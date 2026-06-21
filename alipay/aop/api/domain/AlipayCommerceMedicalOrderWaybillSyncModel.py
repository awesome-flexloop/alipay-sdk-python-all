#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.WaybillItemVO import WaybillItemVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalOrderWaybillSyncModel(AlipayModel):
    carrier_order_no: Optional[str] = None
    items: Optional[List[WaybillItemVO]] = None
    order_no: Optional[str] = None
