#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExportBillkey(AlipayModel):
    address: Optional[str] = None
    billkey: Optional[str] = None
    biz_type: Optional[str] = None
    inst_code: Optional[str] = None
    owner_name: Optional[str] = None
    sub_biz_type: Optional[str] = None
