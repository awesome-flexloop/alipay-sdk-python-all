#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundIdentitypayOrganizationUnsignModel(AlipayModel):
    biz_scene: Optional[str] = None
    out_org_id: Optional[str] = None
    out_org_name: Optional[str] = None
    product_code: Optional[str] = None
    sub_biz_scene: Optional[str] = None
