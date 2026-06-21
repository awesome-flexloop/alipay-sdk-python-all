#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInstserviceDeductSignModel(AlipayModel):
    agent_channel: Optional[str] = None
    agent_code: Optional[str] = None
    bill_key: Optional[str] = None
    biz_type: Optional[str] = None
    ededuct_product_code: Optional[str] = None
    extend_field: Optional[str] = None
    inst_id: Optional[str] = None
    open_id: Optional[str] = None
    pay_mode: Optional[str] = None
    sub_biz_type: Optional[str] = None
    user_id: Optional[str] = None
    verify_id: Optional[str] = None
