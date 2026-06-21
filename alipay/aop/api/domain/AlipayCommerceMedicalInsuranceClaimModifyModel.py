#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ClaimStatusInfo import ClaimStatusInfo
from alipay.aop.api.domain.SerialInfo import SerialInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceClaimModifyModel(AlipayModel):
    apply_no: Optional[str] = None
    claim_no: Optional[str] = None
    claim_status_info: Optional[ClaimStatusInfo] = None
    open_id: Optional[str] = None
    serial_infos: Optional[List[SerialInfo]] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
