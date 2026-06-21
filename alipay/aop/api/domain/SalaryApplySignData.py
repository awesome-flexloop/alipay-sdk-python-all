#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SalaryApplySignData(AlipayModel):
    ori_app_id: Optional[str] = None
    ori_char_set: Optional[str] = None
    ori_out_biz_no: Optional[str] = None
    ori_sign: Optional[str] = None
    ori_sign_type: Optional[str] = None
    partner_id: Optional[str] = None
