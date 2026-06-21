#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundIdentitypayMemberSignModel(AlipayModel):
    authentication_type: Optional[str] = None
    biz_scene: Optional[str] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    member_name: Optional[str] = None
    open_id: Optional[str] = None
    out_member_id: Optional[str] = None
    out_org_id: Optional[str] = None
    product_code: Optional[str] = None
    real_name: Optional[str] = None
    sub_biz_scene: Optional[str] = None
    user_id: Optional[str] = None
