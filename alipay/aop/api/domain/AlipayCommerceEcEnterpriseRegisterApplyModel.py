#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcEnterpriseRegisterApplyModel(AlipayModel):
    enterprise_alias: Optional[str] = None
    enterprise_email: Optional[str] = None
    enterprise_name: Optional[str] = None
    out_biz_no: Optional[str] = None
    parent_enterprise_id: Optional[str] = None
