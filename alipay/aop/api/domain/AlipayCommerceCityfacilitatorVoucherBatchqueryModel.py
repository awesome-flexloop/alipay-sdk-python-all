#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCityfacilitatorVoucherBatchqueryModel(AlipayModel):
    city_code: Optional[str] = None
    trade_nos: Optional[str] = None
