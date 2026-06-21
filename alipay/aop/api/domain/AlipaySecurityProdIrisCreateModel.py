#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdIrisCreateModel(AlipayModel):
    biz_token: Optional[str] = None
    ext_info: Optional[str] = None
    group_id: Optional[str] = None
    iris_str: Optional[str] = None
    operate_type: Optional[str] = None
    out_app_flag: Optional[str] = None
    out_biz_no: Optional[str] = None
    person_id: Optional[str] = None
