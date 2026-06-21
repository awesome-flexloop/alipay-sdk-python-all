#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentOrderSettleTargetDTO(AlipayModel):
    settle_target: Optional[str] = None
    settle_target_openid: Optional[str] = None
    settle_target_uid: Optional[str] = None
    settle_type: Optional[str] = None
