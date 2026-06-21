#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotSdarttoolPrintSendModel(AlipayModel):
    ext_info: Optional[str] = None
    outer_no: Optional[str] = None
    print_content: Optional[str] = None
    print_template: Optional[str] = None
    sence: Optional[str] = None
    sn: Optional[str] = None
    supplier_id: Optional[str] = None
    walk_paper: Optional[str] = None
