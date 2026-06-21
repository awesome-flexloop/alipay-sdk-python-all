#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransferCarUpdateData(AlipayModel):
    activity_end_date: Optional[str] = None
    isv_update_date: Optional[str] = None
    out_id: Optional[str] = None
    price: Optional[str] = None
    status: Optional[str] = None
    vehicle_display_status: Optional[str] = None
