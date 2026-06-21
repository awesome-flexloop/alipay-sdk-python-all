#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIsportalPermissioncheckQueryModel(AlipayModel):
    busvc_cloud_id: Optional[str] = None
    busvc_id: Optional[str] = None
    clv_user_id: Optional[str] = None
    codes: Optional[str] = None
    tnt_inst_id: Optional[str] = None
    ur_id: Optional[str] = None
    uri: Optional[str] = None
    user_id: Optional[str] = None
