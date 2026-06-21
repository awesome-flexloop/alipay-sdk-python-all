#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthBalanceQueryModel(AlipayModel):
    biz_ext_id: Optional[str] = None
    biz_ext_info: Optional[str] = None
    biz_ext_type: Optional[str] = None
    biz_type: Optional[str] = None
    inst_id: Optional[str] = None
    open_id: Optional[str] = None
    product_id: Optional[str] = None
    scene_id: Optional[str] = None
    submit_no: Optional[str] = None
    user_id: Optional[str] = None
