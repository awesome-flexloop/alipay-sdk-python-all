#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransThirdpartyRewardCreateModel(AlipayModel):
    amount: Optional[str] = None
    ext_param: Optional[str] = None
    out_no: Optional[str] = None
    receiver_user_id: Optional[str] = None
    scene: Optional[str] = None
    sender_user_id: Optional[str] = None
    title: Optional[str] = None
