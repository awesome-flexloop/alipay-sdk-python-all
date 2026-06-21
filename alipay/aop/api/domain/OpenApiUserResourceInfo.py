#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiUserResourceInfo(AlipayModel):
    alipay_uid: Optional[str] = None
    busvc_cloud_id: Optional[str] = None
    busvc_domain: Optional[str] = None
    busvc_id: Optional[str] = None
    busvc_no: Optional[str] = None
    clv_user_id: Optional[str] = None
    ur_id: Optional[str] = None
