#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IcpAppletsInfo import IcpAppletsInfo
from alipay.aop.api.domain.IcpAppletsPrincipalInfo import IcpAppletsPrincipalInfo
from alipay.aop.api.domain.IcpSubjectInfo import IcpSubjectInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniIcpApplyModel(AlipayModel):
    icp_applets: Optional[IcpAppletsInfo] = None
    icp_applets_principal_info: Optional[IcpAppletsPrincipalInfo] = None
    icp_subject: Optional[IcpSubjectInfo] = None
