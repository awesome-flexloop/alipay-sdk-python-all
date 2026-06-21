#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FamilyPayQuotaInfo import FamilyPayQuotaInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FamilyPayCardInfo(AlipayModel):
    agreement_no: Optional[str] = None
    apply_no: Optional[str] = None
    card_id: Optional[str] = None
    gmt_valid: Optional[str] = None
    out_biz_no: Optional[str] = None
    payer_id: Optional[str] = None
    payer_open_id: Optional[str] = None
    quota: Optional[FamilyPayQuotaInfo] = None
    quota_remain: Optional[str] = None
    quota_used: Optional[str] = None
    spender_id: Optional[str] = None
    spender_open_id: Optional[str] = None
    status: Optional[str] = None
