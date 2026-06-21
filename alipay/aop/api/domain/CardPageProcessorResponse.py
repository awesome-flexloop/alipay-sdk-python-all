#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardPageProcessorResponse(AlipayModel):
    cancel_type: Optional[str] = None
    card_type: Optional[str] = None
    create_date: Optional[str] = None
    id: Optional[str] = None
    login_id: Optional[str] = None
    merchant_name: Optional[str] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    remain_count: Optional[str] = None
    spc_template_id: Optional[str] = None
    status: Optional[str] = None
    total_count: Optional[str] = None
    user_id: Optional[str] = None
