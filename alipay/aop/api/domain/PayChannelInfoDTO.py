#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayChannelInfoDTO(AlipayModel):
    asset_id: Optional[str] = None
    channel_mode: Optional[str] = None
    inst_id: Optional[str] = None
    pay_channel_debit_credit_type: Optional[str] = None
    pay_tool_type: Optional[str] = None
