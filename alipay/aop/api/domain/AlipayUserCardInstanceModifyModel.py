#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCardInstanceModifyModel(AlipayModel):
    active_date: Optional[str] = None
    balance: Optional[str] = None
    before_level: Optional[str] = None
    card_no: Optional[str] = None
    changed_balance: Optional[str] = None
    changed_point: Optional[str] = None
    expiry_date: Optional[str] = None
    level: Optional[str] = None
    open_id: Optional[str] = None
    point: Optional[str] = None
    user_id: Optional[str] = None
