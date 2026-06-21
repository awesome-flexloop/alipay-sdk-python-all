#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpecifiedChannelParams(AlipayModel):
    asset_id: Optional[str] = None
    asset_type_code: Optional[str] = None
    bank_card_type: Optional[str] = None
    inst_id: Optional[str] = None
    pay_tool_type: Optional[str] = None
