#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcMarketUrlQueryModel(AlipayModel):
    action_id: Optional[str] = None
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    item_id: Optional[str] = None
    open_id: Optional[str] = None
    region_id: Optional[str] = None
    user_id: Optional[str] = None
