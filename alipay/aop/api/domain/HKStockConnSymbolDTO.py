#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HKStockConnSymbolDTO(AlipayModel):
    code: Optional[str] = None
    conn_type: Optional[str] = None
    currency: Optional[str] = None
    date: Optional[str] = None
    listed_join_date: Optional[str] = None
    listed_leave_date: Optional[str] = None
    listed_status: Optional[str] = None
    lot_size: Optional[str] = None
    name: Optional[str] = None
    sub_type: Optional[str] = None
    symbol: Optional[str] = None
    type: Optional[str] = None
