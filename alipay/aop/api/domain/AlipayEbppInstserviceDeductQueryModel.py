#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInstserviceDeductQueryModel(AlipayModel):
    bill_key: Optional[str] = None
    biz_type: Optional[str] = None
    extend_field: Optional[str] = None
    inst_id: Optional[str] = None
    open_id: Optional[str] = None
    operation_type: Optional[str] = None
    process_id: Optional[str] = None
    sub_biz_type: Optional[str] = None
    user_id: Optional[str] = None
