#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFinancialnetAuthEcsignDataprepareCreateModel(AlipayModel):
    back_type: Optional[str] = None
    back_url: Optional[str] = None
    ext_info: Optional[str] = None
    jump_type: Optional[str] = None
    out_order_no: Optional[str] = None
    partner_id: Optional[str] = None
    sign_product_id: Optional[str] = None
    solution_code: Optional[str] = None
    third_part_schema: Optional[str] = None
