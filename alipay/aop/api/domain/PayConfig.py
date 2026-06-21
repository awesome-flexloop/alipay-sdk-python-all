#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayConfig(AlipayModel):
    bank_channel_mode: Optional[str] = None
    card_holder_name: Optional[str] = None
    card_no: Optional[str] = None
    open_asset_role: Optional[str] = None
    open_single_account: Optional[str] = None
    use_bank_channel: Optional[str] = None
