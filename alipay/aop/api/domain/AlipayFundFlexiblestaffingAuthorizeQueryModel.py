#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundFlexiblestaffingAuthorizeQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    principal_account_no: Optional[str] = None
    principal_id: Optional[str] = None
    principal_name: Optional[str] = None
    principal_type: Optional[str] = None
    product_code: Optional[str] = None
