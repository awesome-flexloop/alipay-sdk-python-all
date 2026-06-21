#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenOrderDetail(AlipayModel):
    charge_type: Optional[str] = None
    end_date: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    order_id: Optional[str] = None
    order_name: Optional[str] = None
    order_outer_id: Optional[str] = None
    order_status: Optional[str] = None
    principal_id: Optional[str] = None
    profile_id: Optional[str] = None
    quantity: Optional[str] = None
    sell_mode: Optional[str] = None
    start_date: Optional[str] = None
    total_budget: Optional[str] = None
    user_id: Optional[str] = None
