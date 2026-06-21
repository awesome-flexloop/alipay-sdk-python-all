#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EnterpriseInformation import EnterpriseInformation
from alipay.aop.api.domain.Pariticipant import Pariticipant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserFlexiblestaffingRiskconsultApplyModel(AlipayModel):
    biz_scene: Optional[str] = None
    consult_party: Optional[Pariticipant] = None
    enterprise_info: Optional[EnterpriseInformation] = None
    out_biz_no: Optional[str] = None
    position: Optional[str] = None
    product_code: Optional[str] = None
    risk_scene: Optional[str] = None
