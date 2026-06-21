#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountMemberAddModel(AlipayModel):
    biz_scene: Optional[str] = None
    expire_time: Optional[str] = None
    invitee_id: Optional[str] = None
    invitee_type: Optional[str] = None
    inviter_id: Optional[str] = None
    inviter_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
