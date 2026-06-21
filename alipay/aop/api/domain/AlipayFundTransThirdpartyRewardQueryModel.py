#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransThirdpartyRewardQueryModel(AlipayModel):
    scene: Optional[str] = None
    sender_user_id: Optional[str] = None
    transfer_no: Optional[str] = None
