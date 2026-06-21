#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RetailKbcodeQueryVo(AlipayModel):
    batch_id: Optional[str] = None
    code_template: Optional[str] = None
    code_tip: Optional[str] = None
    code_url: Optional[str] = None
    create_time: Optional[str] = None
    qr_code: Optional[str] = None
    resource_url: Optional[str] = None
    salesman: Optional[str] = None
