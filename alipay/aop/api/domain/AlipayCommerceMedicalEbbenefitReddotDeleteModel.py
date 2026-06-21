#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalEbbenefitReddotDeleteModel(AlipayModel):
    eb_user_id: Optional[str] = None
    inquiry_mode: Optional[str] = None
    order_id: Optional[str] = None
    order_type: Optional[str] = None
    out_order_id: Optional[str] = None
    out_parent_order_id: Optional[str] = None
    out_sub_user_id: Optional[str] = None
    out_user_id: Optional[str] = None
