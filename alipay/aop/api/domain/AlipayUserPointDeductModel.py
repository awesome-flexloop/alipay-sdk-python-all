#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserPointDeductModel(AlipayModel):
    benefit_id: Optional[str] = None
    biz_date: Optional[str] = None
    biz_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    prod_title: Optional[str] = None
    sub_biz_type: Optional[str] = None
