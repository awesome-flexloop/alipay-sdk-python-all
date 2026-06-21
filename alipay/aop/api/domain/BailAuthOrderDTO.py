#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BailAuthOrderDTO(AlipayModel):
    agreement_no: Optional[str] = None
    amount: Optional[str] = None
    auth_no: Optional[str] = None
    bail_status: Optional[str] = None
    fund_entrust_type: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    open_id: Optional[str] = None
    order_title: Optional[str] = None
    partner_open_id: Optional[str] = None
    partner_user_id: Optional[str] = None
    product_code: Optional[str] = None
    scene_code: Optional[str] = None
    scene_desc: Optional[str] = None
    user_id: Optional[str] = None
