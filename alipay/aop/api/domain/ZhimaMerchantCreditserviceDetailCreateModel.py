#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BaseInfoConfig import BaseInfoConfig
from alipay.aop.api.domain.PromiseConfig import PromiseConfig
from alipay.aop.api.domain.RiskConfig import RiskConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantCreditserviceDetailCreateModel(AlipayModel):
    base_info_config: Optional[BaseInfoConfig] = None
    biz_no: Optional[str] = None
    create_type: Optional[str] = None
    extra_info: Optional[str] = None
    promise_config: Optional[PromiseConfig] = None
    risk_config: Optional[RiskConfig] = None
    smid: Optional[str] = None
    solution_id: Optional[str] = None
    sub_pid: Optional[str] = None
