#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BaseInfoApiConfig import BaseInfoApiConfig
from alipay.aop.api.domain.ExtInfoApiConfig import ExtInfoApiConfig
from alipay.aop.api.domain.PromiseApiConfig import PromiseApiConfig
from alipay.aop.api.domain.RiskApiConfig import RiskApiConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaMerchantCreditserviceModifyModel(AlipayModel):
    base_info_config: Optional[BaseInfoApiConfig] = None
    credit_service_id: Optional[str] = None
    evaluation_risk_configs: Optional[List[RiskApiConfig]] = None
    ext_info_config: Optional[ExtInfoApiConfig] = None
    promise_config: Optional[PromiseApiConfig] = None
    risk_config: Optional[RiskApiConfig] = None
