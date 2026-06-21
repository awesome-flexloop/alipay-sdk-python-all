#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportTaxiDriverqrcodetradeQueryModel(AlipayModel):
    begin_time: Optional[str] = None
    driver_open_id: Optional[str] = None
    driver_user_id: Optional[str] = None
    end_time: Optional[str] = None
