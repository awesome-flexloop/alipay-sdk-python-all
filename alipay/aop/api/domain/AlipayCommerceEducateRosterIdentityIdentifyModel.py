#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateRosterIdentityIdentifyModel(AlipayModel):
    inst_id: Optional[str] = None
    open_id: Optional[str] = None
    poi_id: Optional[str] = None
    poi_name: Optional[str] = None
    scene: Optional[str] = None
    user_id: Optional[str] = None
