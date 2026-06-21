#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantIndirectIotQueryModel(AlipayModel):
    device_id: Optional[str] = None
    device_id_type: Optional[str] = None
    occasion: Optional[str] = None
    play_mode: Optional[str] = None
    smid: Optional[str] = None
    suppler_id: Optional[str] = None
    trade_id: Optional[str] = None
    trade_type: Optional[str] = None
