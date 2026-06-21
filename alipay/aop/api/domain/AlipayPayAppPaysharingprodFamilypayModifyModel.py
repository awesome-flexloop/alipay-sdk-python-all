#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FamilyPayBizUserInfo import FamilyPayBizUserInfo
from alipay.aop.api.domain.FamilyPayQuotaInfo import FamilyPayQuotaInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppPaysharingprodFamilypayModifyModel(AlipayModel):
    card_id: Optional[str] = None
    modify_type: Optional[str] = None
    quota_info: Optional[FamilyPayQuotaInfo] = None
    self_role: Optional[str] = None
    source: Optional[str] = None
    user_info: Optional[FamilyPayBizUserInfo] = None
