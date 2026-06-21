#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CommercializationCustomizeRuleReq import CommercializationCustomizeRuleReq
from alipay.aop.api.domain.RcsmartCommonAppInfo import RcsmartCommonAppInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceRcservsmartCustomizerulePublishModel(AlipayModel):
    app_info: Optional[RcsmartCommonAppInfo] = None
    rcsmart_biz_request: Optional[CommercializationCustomizeRuleReq] = None
