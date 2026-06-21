#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FamilyPayBizUserInfo import FamilyPayBizUserInfo
from alipay.aop.api.domain.FamilyPayQuotaInfo import FamilyPayQuotaInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppPaysharingprodFamilypaySignModel(AlipayModel):
    out_biz_no: Optional[str] = None
    payer_info: Optional[FamilyPayBizUserInfo] = None
    quota_info: Optional[FamilyPayQuotaInfo] = None
    return_path: Optional[str] = None
    source: Optional[str] = None
    spender_info: Optional[FamilyPayBizUserInfo] = None
