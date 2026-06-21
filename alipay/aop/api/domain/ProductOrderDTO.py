#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SignActivityDTO import SignActivityDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductOrderDTO(AlipayModel):
    active_datetime: Optional[str] = None
    inactive_datetime: Optional[str] = None
    order_id: Optional[str] = None
    order_user_id: Optional[str] = None
    ordered_channel: Optional[str] = None
    ordering_datetime: Optional[str] = None
    out_merchant_id: Optional[str] = None
    prod_name: Optional[str] = None
    ps_code: Optional[str] = None
    sign_activity_dto: Optional[SignActivityDTO] = None
    status: Optional[str] = None
