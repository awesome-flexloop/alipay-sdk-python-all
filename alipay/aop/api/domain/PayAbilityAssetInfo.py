#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayAbilityAssetInfo(AlipayModel):
    asset_type_code: Optional[str] = None
    channel_code: Optional[str] = None
    enough: Optional[str] = None
    has_history_pay_success: Optional[str] = None
    inst_id: Optional[str] = None
    inst_name: Optional[str] = None
