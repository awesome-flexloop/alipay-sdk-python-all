#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpProductCodeApplyModel(AlipayModel):
    apply_desc: Optional[str] = None
    code_num: Optional[str] = None
    org_biz_no: Optional[str] = None
    product_list: Optional[str] = None
