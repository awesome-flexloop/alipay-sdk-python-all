#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ApprovedInfo import ApprovedInfo
from alipay.aop.api.domain.RefundedInfo import RefundedInfo
from alipay.aop.api.domain.VerifiedInfo import VerifiedInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantEvisaStatusSyncModel(AlipayModel):
    action_type: Optional[str] = None
    approved_infos: Optional[List[ApprovedInfo]] = None
    biz_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    refunded_infos: Optional[List[RefundedInfo]] = None
    scene_type: Optional[str] = None
    verified_infos: Optional[List[VerifiedInfo]] = None
