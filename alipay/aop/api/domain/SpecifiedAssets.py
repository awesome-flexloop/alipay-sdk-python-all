#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpecifiedAssets(AlipayModel):
    bank_card_no: Optional[str] = None
    inst_id: Optional[str] = None
    pay_tool_type: Optional[str] = None
    specified_reason_code: Optional[str] = None
