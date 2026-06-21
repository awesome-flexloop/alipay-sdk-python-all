#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceRegisterModifyModel(AlipayModel):
    action: Optional[str] = None
    ext_json: Optional[str] = None
    register_id: Optional[str] = None
