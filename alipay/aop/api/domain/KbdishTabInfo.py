#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishTabInfo(AlipayModel):
    area_id: Optional[str] = None
    create_user: Optional[str] = None
    fee_price: Optional[str] = None
    seat_count: Optional[str] = None
    tab_id: Optional[str] = None
    tab_name: Optional[str] = None
    tab_sort: Optional[str] = None
    tab_tstatus: Optional[str] = None
    update_user: Optional[str] = None
