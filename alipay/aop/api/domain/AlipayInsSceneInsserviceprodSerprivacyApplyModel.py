#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ServiceConsultFactor import ServiceConsultFactor
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneInsserviceprodSerprivacyApplyModel(AlipayModel):
    apply_order_no: Optional[str] = None
    biz_code: Optional[str] = None
    consult_factor_list: Optional[List[ServiceConsultFactor]] = None
    contract_no: Optional[str] = None
    request_no: Optional[str] = None
