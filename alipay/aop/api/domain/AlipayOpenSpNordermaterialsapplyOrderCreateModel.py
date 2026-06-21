#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNordermaterialsapplyOrderCreateModel(AlipayModel):
    channel: Optional[str] = None
    combined_order_no: Optional[str] = None
    materials_template_code: Optional[str] = None
    test_flag: Optional[str] = None
