#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApprovalQuery import ApprovalQuery
from alipay.aop.api.domain.RcsmartCommonAppInfo import RcsmartCommonAppInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceRcservcenterRcsmartQueryModel(AlipayModel):
    app_info: Optional[RcsmartCommonAppInfo] = None
    approval_query: Optional[ApprovalQuery] = None
