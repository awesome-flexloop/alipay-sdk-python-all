#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.QYBMapInfo import QYBMapInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserQuanyibaoOpenbenefitSendModel(AlipayModel):
    alipay_login_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    benefit_id: Optional[str] = None
    ext_info: Optional[List[QYBMapInfo]] = None
    memo: Optional[str] = None
    open_id: Optional[str] = None
    third_biz_no: Optional[str] = None
