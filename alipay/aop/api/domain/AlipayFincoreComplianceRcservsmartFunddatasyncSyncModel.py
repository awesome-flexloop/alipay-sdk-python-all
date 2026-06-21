#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CommercializationSyncDataReq import CommercializationSyncDataReq
from alipay.aop.api.domain.RcsmartCommonAppInfo import RcsmartCommonAppInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceRcservsmartFunddatasyncSyncModel(AlipayModel):
    app_info: Optional[RcsmartCommonAppInfo] = None
    rcsmart_biz_request: Optional[CommercializationSyncDataReq] = None
