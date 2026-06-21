#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CommercializationDeleteRuleReq import CommercializationDeleteRuleReq
from alipay.aop.api.domain.RcsmartCommonAppInfo import RcsmartCommonAppInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceRcservsmartCustomizeruleDeleteModel(AlipayModel):
    app_info: Optional[RcsmartCommonAppInfo] = None
    rcsmart_biz_request: Optional[CommercializationDeleteRuleReq] = None
