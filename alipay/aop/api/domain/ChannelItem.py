#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChannelItem(AlipayModel):
    asset_id: Optional[str] = None
    asset_type: Optional[str] = None
    asset_type_code: Optional[str] = None
    channel_index: Optional[str] = None
    inst_id: Optional[str] = None
    logo: Optional[str] = None
    name: Optional[str] = None
    recommend_tip: Optional[str] = None
