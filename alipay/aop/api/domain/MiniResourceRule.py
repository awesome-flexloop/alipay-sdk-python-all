#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MiniResourceRule(AlipayModel):
    floor_id: Optional[str] = None
    identity_id: Optional[str] = None
    identity_name: Optional[str] = None
    item_id_list: Optional[str] = None
    origin: Optional[str] = None
    rule_id: Optional[str] = None
    rule_name: Optional[str] = None
    type: Optional[str] = None
