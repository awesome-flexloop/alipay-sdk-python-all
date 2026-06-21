#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SpecifyUserInfo import SpecifyUserInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserDtbankcustChannelvoucherSendModel(AlipayModel):
    activity_id: Optional[str] = None
    logon_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    phone_id: Optional[str] = None
    specify_user_info: Optional[SpecifyUserInfo] = None
    user_id: Optional[str] = None
