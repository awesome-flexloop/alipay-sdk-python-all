#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntstarshipShareAcceptModel(AlipayModel):
    activity_id: Optional[str] = None
    invite_date: Optional[str] = None
    inviter_id: Optional[str] = None
    sku_id: Optional[str] = None
