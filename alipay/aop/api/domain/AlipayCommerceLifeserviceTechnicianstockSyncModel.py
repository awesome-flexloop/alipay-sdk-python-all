#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceTechnicianstockSyncModel(AlipayModel):
    out_technician_id: Optional[str] = None
    shop_id: Optional[str] = None
    status: Optional[str] = None
    stock_date: Optional[str] = None
    stock_end_time: Optional[str] = None
    stock_start_time: Optional[str] = None
    technician_id: Optional[str] = None
