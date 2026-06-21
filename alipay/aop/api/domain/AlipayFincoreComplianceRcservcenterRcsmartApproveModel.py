#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RcsmartCommonAppInfo import RcsmartCommonAppInfo
from alipay.aop.api.domain.RcsmartCommonApprovalReq import RcsmartCommonApprovalReq
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceRcservcenterRcsmartApproveModel(AlipayModel):
    app_info: Optional[RcsmartCommonAppInfo] = None
    commercialization_approval_req: Optional[RcsmartCommonApprovalReq] = None
