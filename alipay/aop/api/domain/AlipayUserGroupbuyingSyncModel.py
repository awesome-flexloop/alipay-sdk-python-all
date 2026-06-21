#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserGroupbuyingSyncModel(AlipayModel):
    group_expire: Optional[str] = None
    group_id: Optional[str] = None
    havana_id: Optional[str] = None
    item_id: Optional[str] = None
