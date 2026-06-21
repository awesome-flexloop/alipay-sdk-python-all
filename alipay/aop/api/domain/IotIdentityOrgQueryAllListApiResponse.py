#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IotIdentityOrgQueryAllApiResponse import IotIdentityOrgQueryAllApiResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IotIdentityOrgQueryAllListApiResponse(AlipayModel):
    orgs: Optional[List[IotIdentityOrgQueryAllApiResponse]] = None
