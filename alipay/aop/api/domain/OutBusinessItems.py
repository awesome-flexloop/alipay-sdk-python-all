#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OutBusinessItems(AlipayModel):
    out_business_name: Optional[str] = None
    out_business_no: Optional[str] = None
    out_business_sale_price: Optional[str] = None
    out_custom_no: Optional[str] = None
    out_settle_no: Optional[str] = None
    out_writeoff_no: Optional[str] = None
    to_subject_id: Optional[str] = None
    to_subject_type: Optional[str] = None
    writeoff_price: Optional[str] = None
    writeoff_time: Optional[str] = None
