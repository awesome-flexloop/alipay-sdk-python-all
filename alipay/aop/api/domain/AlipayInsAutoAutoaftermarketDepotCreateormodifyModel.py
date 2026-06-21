#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsAutoAutoaftermarketDepotCreateormodifyModel(AlipayModel):
    action_type: Optional[str] = None
    business_end_time: Optional[str] = None
    business_start_time: Optional[str] = None
    calendars: Optional[str] = None
    depot_account: Optional[str] = None
    depot_address: Optional[str] = None
    depot_id: Optional[str] = None
    depot_name: Optional[str] = None
    extra: Optional[str] = None
    phone: Optional[str] = None
    repair_scope: Optional[str] = None
    threshold: Optional[str] = None
