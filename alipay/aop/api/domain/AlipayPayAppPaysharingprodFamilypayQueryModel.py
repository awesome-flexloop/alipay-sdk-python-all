#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FamilyPayBizUserInfo import FamilyPayBizUserInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppPaysharingprodFamilypayQueryModel(AlipayModel):
    apply_no: Optional[str] = None
    card_id: Optional[str] = None
    source: Optional[str] = None
    user_info: Optional[FamilyPayBizUserInfo] = None
