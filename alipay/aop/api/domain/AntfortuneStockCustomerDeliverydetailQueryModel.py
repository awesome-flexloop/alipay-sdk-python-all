#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneStockCustomerDeliverydetailQueryModel(AlipayModel):
    agreement_no: Optional[str] = None
    position_code: Optional[str] = None
    position_feature: Optional[str] = None
