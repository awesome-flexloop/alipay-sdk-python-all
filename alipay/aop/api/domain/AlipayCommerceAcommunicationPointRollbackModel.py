#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationPointRollbackModel(AlipayModel):
    open_id: Optional[str] = None
    order_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    to_roll_back_order_id: Optional[str] = None
    to_roll_back_out_biz_no: Optional[str] = None
    user_id: Optional[str] = None
