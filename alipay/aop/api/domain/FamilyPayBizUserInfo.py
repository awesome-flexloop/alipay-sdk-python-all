#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FamilyPayBizUserInfo(AlipayModel):
    alipay_user_id: Optional[str] = None
    biz_user_id: Optional[str] = None
    create_time: Optional[str] = None
    id_card: Optional[str] = None
    mobile_no: Optional[str] = None
    name: Optional[str] = None
    nick_name: Optional[str] = None
    open_id: Optional[str] = None
