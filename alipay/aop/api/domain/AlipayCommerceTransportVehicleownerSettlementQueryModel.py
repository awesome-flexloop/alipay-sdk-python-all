#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportVehicleownerSettlementQueryModel(AlipayModel):
    biz_agreement_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    trade_no: Optional[str] = None
